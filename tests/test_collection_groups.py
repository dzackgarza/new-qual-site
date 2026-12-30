"""One collection matrix exercises the actual model, catalog, audit and authoring consumers."""
from __future__ import annotations

import sqlite3
import subprocess
from pathlib import Path

import pytest
import yaml

from qualc.audit import check_collection_lists_problems, check_collection_problem_references, orphan_ids
from qualc.authoring import Corpus, card_header, dangling_references
from qualc.diagnostics import DiagnosticCode
from qualc.emit import _collection_counts, _collection_rows
from qualc.index import build, validate
from qualc.model import CollectionCard, CompilationSource, ParsedCard, collection_groups

DATE = {"kind": "year", "year": 2020}
VOCAB = {"areas": {"algebra"}, "institutions": {"uga"}, "textbooks": {"dummit-foote"}}


def _source(kind, **members):
    metadata = {
        "university-exam": {"area": "algebra", "institution": "uga"},
        "homework": {"area": "algebra"},
        "textbook": {"textbook": "dummit-foote"},
        "compilation": {},
    }
    return {"source_kind": kind, "date": DATE, **metadata[kind], **members}


def _section(name, *entries):
    return {"name": name, "problems": list(entries)}


def _write_card(root, cid, kind, **fields):
    meta = {
        "schema": "qual/card@1", "id": cid, "kind": kind, "title": cid,
        "classification": {"areas": ["algebra"], "topics": []},
        "relations": [], "review": "draft", **fields,
    }
    path = root / "corpus" / f"{cid}.md"
    path.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False) + "---\n")
    return ParsedCard(card=card_header(path.read_text(), path), ast="[]", source_path=str(path), sections=[])


@pytest.fixture
def matrix(tmp_path):
    (tmp_path / "corpus").mkdir()
    (tmp_path / "publications").mkdir()
    cards = [
        _write_card(tmp_path, cid, "problem")
        for cid in ("P-INDEXP", "E-CENTER", "P-ORPHAN")
    ]
    sources = {
        "SRC-EXAM": _source("university-exam", problems=["P-INDEXP", {"id": "P-INDEXP", "comment": "again"}]),
        "SRC-HW": _source("homework", problems=["E-CENTER"]),
        "SRC-DIRECT": _source("compilation", problems=["E-CENTER"]),
        "SRC-BOOK": _source("textbook", sections=[_section("A", "SRC-EXAM"), _section("Empty")]),
        "SRC-RIGHT": _source("compilation", sections=[_section("R", "SRC-EXAM")]),
        "SRC-ROOT": _source("compilation", sections=[
            _section("Repeat", {"id": "SRC-BOOK", "comment": "left"}, "SRC-RIGHT"),
            _section("Repeat", "P-INDEXP"), _section("Empty"),
        ]),
        "SRC-EMPTY-EXAM": _source("university-exam"),
        "SRC-EMPTY-HW": _source("homework"),
        "SRC-EMPTY-COMP": _source("compilation"),
        "SRC-EMPTY-BOOK": _source("textbook"),
        "SRC-EMPTY-NAMED": _source("compilation", sections=[_section("Named")]),
        "SRC-EMPTY-BOOK-NAMED": _source("textbook", sections=[_section("Named")]),
        "SRC-CYCLE-A": _source("compilation", sections=[_section("A", "SRC-CYCLE-B")]),
        "SRC-CYCLE-B": _source("compilation", sections=[_section("B", "P-INDEXP", "SRC-CYCLE-A")]),
    }
    cards.extend(_write_card(tmp_path, cid, "collection", source=source) for cid, source in sources.items())
    return tmp_path, cards


def _git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def _commit(root):
    _git(root, "init", "-q")
    _git(root, "config", "user.name", "Fixture")
    _git(root, "config", "user.email", "fixture@example.invalid")
    _git(root, "config", "commit.gpgsign", "false")
    _git(root, "config", "core.hooksPath", str(root / ".git" / "hooks"))
    _git(root, "add", "corpus")
    _git(root, "commit", "-qm", "Fixture")
    return _git(root, "rev-parse", "HEAD")


def _members(groups):
    return [(ordinal, name, [(entry.id, entry.comment) for entry in entries])
            for ordinal, name, entries in groups]


def _locations(appearance):
    return [(location.collection.id, location.section, location.position, location.comment)
            for location in appearance.locations]


def test_ordered_groups_across_consumers(matrix, monkeypatch):
    root, cards = matrix
    expected = {
        "SRC-EXAM": [(None, None, [("P-INDEXP", None), ("P-INDEXP", "again")])],
        "SRC-HW": [(None, None, [("E-CENTER", None)])],
        "SRC-DIRECT": [(None, None, [("E-CENTER", None)])],
        "SRC-BOOK": [(0, "A", [("SRC-EXAM", None)]), (1, "Empty", [])],
        "SRC-RIGHT": [(0, "R", [("SRC-EXAM", None)])],
        "SRC-ROOT": [(0, "Repeat", [("SRC-BOOK", "left"), ("SRC-RIGHT", None)]),
                     (1, "Repeat", [("P-INDEXP", None)]), (2, "Empty", [])],
        "SRC-EMPTY-EXAM": [(None, None, [])],
        "SRC-EMPTY-HW": [(None, None, [])],
        "SRC-EMPTY-COMP": [(None, None, [])],
        "SRC-EMPTY-BOOK": [],
        "SRC-EMPTY-NAMED": [(0, "Named", [])],
        "SRC-EMPTY-BOOK-NAMED": [(0, "Named", [])],
        "SRC-CYCLE-A": [(0, "A", [("SRC-CYCLE-B", None)])],
        "SRC-CYCLE-B": [(0, "B", [("P-INDEXP", None), ("SRC-CYCLE-A", None)])],
    }
    for item in cards:
        card = item.card
        if isinstance(card, CollectionCard):
            groups = list(collection_groups(card.source))
            assert _members(groups) == expected[card.id]
            for ordinal, _, entries in groups:
                assert entries is (card.source.problems if ordinal is None else card.source.sections[ordinal].problems)
            if isinstance(card.source, CompilationSource):
                assert card.source.listed_problem_ids() == [
                    cid for _, _, entries in expected[card.id] for cid, _ in entries if cid.startswith(("P-", "E-"))
                ]

    assert validate(cards, VOCAB) == []
    assert check_collection_problem_references(cards).violations == []
    assert check_collection_lists_problems(cards).violations == [
        "SRC-EMPTY-EXAM: exam collection lists no problems",
        "SRC-EMPTY-HW: homework collection lists no problems",
        "SRC-EMPTY-COMP: compilation collection lists no problems",
        "SRC-EMPTY-BOOK: textbook collection has no sections",
    ]
    assert orphan_ids(cards, [], root) == {"P-ORPHAN"}

    db = root / "catalog.sqlite"
    build(cards, db, {"uga": "University of Georgia"}, {})
    with sqlite3.connect(db) as con:
        for cid, groups in expected.items():
            rows = [(ordinal, name, position, target, comment)
                    for ordinal, name, entries in groups
                    for position, (target, comment) in enumerate(entries)]
            assert con.execute(
                "select section_ordinal, section_name, ordinal, problem_id, comment "
                "from collection_problems where collection_id=? "
                "order by coalesce(section_ordinal, -1), ordinal", (cid,),
            ).fetchall() == rows
            assert [tuple(row)[:5] for row in _collection_rows(con, cid)] == rows
            con.row_factory = None
        assert _collection_counts(con) == {
            "SRC-EXAM": 1, "SRC-HW": 1, "SRC-DIRECT": 1, "SRC-BOOK": 1,
            "SRC-RIGHT": 1, "SRC-ROOT": 1, "SRC-CYCLE-A": 1, "SRC-CYCLE-B": 1,
        }

    corpus = Corpus(root)
    paths = corpus.appearances("SRC-ROOT")
    assert [appearance.card_id for appearance in paths] == ["P-INDEXP"] * 5
    left = [("SRC-ROOT", "Repeat", 1, "left"), ("SRC-BOOK", "A", 1, None)]
    right = [("SRC-ROOT", "Repeat", 2, None), ("SRC-RIGHT", "R", 1, None)]
    assert [_locations(appearance) for appearance in paths] == [
        left + [("SRC-EXAM", "", 1, None)],
        left + [("SRC-EXAM", "", 2, "again")],
        right + [("SRC-EXAM", "", 1, None)],
        right + [("SRC-EXAM", "", 2, "again")],
        [("SRC-ROOT", "Repeat", 1, None)],
    ]
    assert corpus.appearances("SRC-ROOT", "Empty") == []
    assert corpus.appearances("SRC-EMPTY-NAMED", "Named") == []
    assert corpus.appearances("SRC-EMPTY-BOOK") == []
    with pytest.raises(ValueError, match="Section must match exactly one authored name"):
        corpus.appearances("SRC-ROOT", "Repeat")
    with pytest.raises(ValueError, match="Collection cycle: SRC-CYCLE-A -> SRC-CYCLE-B -> SRC-CYCLE-A"):
        corpus.appearances("SRC-CYCLE-A")

    tip = _commit(root)
    monkeypatch.chdir(root)
    assert dangling_references(tip) == []


def test_reference_diagnostics_keep_consumer_policy(matrix, monkeypatch):
    root, cards = matrix
    cards.extend([
        _write_card(root, "P-WRONG", "definition"),
        _write_card(root, "SRC-WRONG", "problem"),
        _write_card(root, "SRC-BAD", "collection", source=_source(
            "compilation", sections=[_section("Bad", "P-MISSING", "P-WRONG", "SRC-WRONG")],
        )),
    ])
    errors = validate(cards, VOCAB)
    assert [error.code for error in errors] == [DiagnosticCode.DANGLING_MEMBER]
    assert check_collection_problem_references(cards).violations == [
        "SRC-BAD: lists unknown id P-MISSING",
        "SRC-BAD: lists P-WRONG which is kind 'definition', not 'problem'",
        "SRC-BAD: lists SRC-WRONG which is kind 'problem', not 'collection'",
    ]
    with pytest.raises(ValueError, match="Expected a collection: SRC-WRONG"):
        Corpus(root).appearances("SRC-BAD")

    tip = _commit(root)
    _write_card(root, "P-MISSING", "problem")
    monkeypatch.chdir(root)
    assert dangling_references(tip) == ["corpus/SRC-BAD.md: lists 'P-MISSING', which has no card"]


@pytest.mark.parametrize("discriminator", ['"kind": collection', "kind: *discriminator"])
def test_discriminator_after_structured_metadata(matrix, monkeypatch, discriminator):
    root, _ = matrix
    _write_card(root, "SRC-ALIAS", "collection", source=_source("homework", problems=["P-MISSING"]))
    path = root / "corpus/SRC-ALIAS.md"
    text = path.read_text().replace("kind: collection\n", "").replace(
        "title: SRC-ALIAS\n", "title: &discriminator collection\n",
    ).replace("relations: []\n", f"relations: []\n{discriminator}\n")
    path.write_text(text)
    assert isinstance(card_header(text, path), CollectionCard)
    tip = _commit(root)
    monkeypatch.chdir(root)
    assert dangling_references(tip) == ["corpus/SRC-ALIAS.md: lists 'P-MISSING', which has no card"]
