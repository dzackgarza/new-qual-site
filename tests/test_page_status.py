"""Internal proof records remain authoritative; public pages link mathematics without publishing those records."""

from __future__ import annotations

import re
import sqlite3
import urllib.error
import urllib.request
from pathlib import Path

import pytest
import yaml
from conftest import ROOT, diagnostic_codes, fixture_repo, run_qualc
from qualc import certificates
from qualc import static_site
from qualc.crawl import crawl
from qualc.diagnostics import DiagnosticCode

PROBLEM = """---
schema: qual/card@1
id: {id}
kind: problem
title: {title}
classification:
  areas:
  - algebra
  topics:
  - Groups
relations: []
review: {review}
audit:
- event: source-checked
  by: claude
  date: 2026-02-11
  note: The statement was compared with the printed exercise.
- event: solution-written
  by: claude
  date: 2026-02-12
---

::: problem
Let $G$ be a group of order $p^2$. Show that $G$ is abelian.
:::

::: solution
The centre is nontrivial, and $G/Z(G)$ is cyclic, so $G$ is abelian.
:::

::: remark
The corresponding assertion for groups of prime-cubed order is false.
:::
"""

COLLECTION = """---
schema: qual/card@1
id: SRC-STATUS-SHEET
kind: collection
title: A sheet with one problem of each status
classification:
  areas:
  - algebra
  topics: []
relations: []
review: draft
source:
  source_kind: homework
  area: algebra
  date:
    kind: academic-term
    year: 2020
    term: spring
  problems:
  - P-DRAFT-ONE
  - P-REVIEWED-ONE
  - P-CERTIFIED-ONE
---

::: remark
Three problems, one per proof status.
:::
"""

PART_COLLECTION = """---
schema: qual/card@1
id: SRC-STATUS-PART
kind: collection
title: A sheet with one problem whose certificate proves a part of it
classification:
  areas:
  - algebra
  topics: []
relations: []
review: draft
source:
  source_kind: homework
  area: algebra
  date:
    kind: academic-term
    year: 2020
    term: spring
  problems:
  - P-PART-ONE
---

::: remark
One problem, whose certificate row names the claim it proves rather than the
whole statement.
:::
"""

CERTIFICATE_README = """# Proof artifacts

## 1. Group lemmas proved in Lean

| File | Card | What it proves | Covers |
| --- | --- | --- | --- |
| `cards/CertifiedOne.lean` | `P-CERTIFIED-ONE` | The fixture statement about groups of order $p^2$. | the statement |
| `cards/PartOne.lean` | `P-PART-ONE` | That the centre of a group of order $p^2$ is nontrivial, which is one step of the fixture statement. | part |

## 6. Chapter 1 step repairs: expository, with the backing theorem checked

No machine certificate exists for any of them.

| Card | What the repair does | Backing |
| --- | --- | --- |
| `P-REVIEWED-ONE` | rewrites a closing step | the source's own computation; see `cards/CertifiedOne.lean` |
"""

CARDS = {
    "P-DRAFT-ONE.md": PROBLEM.format(id="P-DRAFT-ONE", title="A group of order $p^2$ is abelian", review="draft"),
    "P-REVIEWED-ONE.md": PROBLEM.format(id="P-REVIEWED-ONE", title="A group of order $p^2$ is abelian, reviewed", review="reviewed"),
    "P-CERTIFIED-ONE.md": PROBLEM.format(id="P-CERTIFIED-ONE", title="A group of order $p^2$ is abelian, certified", review="draft"),
    "P-PART-ONE.md": PROBLEM.format(id="P-PART-ONE", title="A group of order $p^2$ is abelian, part certified", review="draft"),
    "SRC-STATUS-SHEET.md": COLLECTION,
    "SRC-STATUS-PART.md": PART_COLLECTION,
}


def _repo(tmp_path: Path) -> Path:
    work = fixture_repo(tmp_path, CARDS)
    (work / "wiki" / "index.md").write_text("---\ntitle: Wiki\norder: 1\n---\n\n# Wiki\n")
    (work / "proofs" / "cards").mkdir(parents=True)
    (work / "proofs" / "README.md").write_text(CERTIFICATE_README)
    (work / "proofs" / "cards" / "CertifiedOne.lean").write_text("-- the fixture certificate\ntheorem fixture : True := trivial\n")
    (work / "proofs" / "cards" / "PartOne.lean").write_text(
        "-- the fixture certificate for one step\ntheorem centre_nontrivial : True := trivial\n"
    )
    return work


@pytest.fixture(scope="module")
def built(tmp_path_factory: pytest.TempPathFactory) -> Path:
    work = _repo(tmp_path_factory.mktemp("status"))
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    return work / "build" / "quarto" / "_site"


def page(site: Path, name: str) -> str:
    return (site / name).read_text()


def flat(text: str) -> str:
    """One line, so an assertion is about the sentence and not about wrapping."""
    return re.sub(r"\s+", " ", text)


@pytest.mark.parametrize(
    ("card_id", "status"),
    (
        ("P-DRAFT-ONE", "draft"),
        ("P-REVIEWED-ONE", "reviewed"),
        ("P-CERTIFIED-ONE", "certified"),
        ("P-PART-ONE", "draft"),
    ),
)
def test_proof_status_remains_private(built: Path, card_id: str, status: str) -> None:
    with sqlite3.connect(built.parents[1] / "catalog.sqlite") as con:
        assert con.execute("select status from cards where id = ?", (card_id,)).fetchone() == (status,)
    text = page(built, f"tag/{card_id}.html")
    assert 'class="page-fact page-status"' not in text
    assert "<dt>Status</dt>" not in text
    meta = yaml.safe_load(page(built.parent, f"tag/{card_id}.qmd").split("---\n", 2)[1])
    assert {"review", "proof_status", "audit"}.isdisjoint(meta)


def test_a_certified_page_links_its_certificate_and_names_the_tool(built: Path) -> None:
    text = page(built, "tag/P-CERTIFIED-ONE.html")

    assert 'href="../proofs/cards/CertifiedOne.lean"' in text
    assert "<code>proofs/cards/CertifiedOne.lean</code>" in text
    assert "Lean <a href=" in text
    assert (built / "proofs" / "cards" / "CertifiedOne.lean").is_file()


def test_a_page_without_a_certificate_links_none(built: Path) -> None:
    for name in ("tag/P-DRAFT-ONE.html", "tag/P-REVIEWED-ONE.html"):
        assert "proofs/cards/" not in page(built, name)


def test_a_row_that_proves_part_of_the_statement_leaves_the_card_a_draft(built: Path) -> None:
    """Issue #142: a certificate for one claim does not certify the statement.

    The fixture row says `part`, so the card stays a draft and the page says what
    the row proves instead of claiming the statement. Both are read through the
    build -- the page, and the catalog column it was rendered from.
    """
    text = page(built, "tag/P-PART-ONE.html")

    assert "page-status" not in text
    assert "<dt>Proof references</dt>" in text
    assert "(part of the statement)" in text
    assert 'href="../proofs/cards/PartOne.lean"' in text

    con = sqlite3.connect(built.parents[1] / "catalog.sqlite")
    status = con.execute("select status from cards where id = 'P-PART-ONE'").fetchone()[0]
    con.close()

    assert status == "draft"


def test_a_certificate_row_that_does_not_say_what_it_proves_is_a_corpus_error(tmp_path: Path) -> None:
    """A row without a `Covers` cell names no claim, so it certifies nothing."""
    work = _repo(tmp_path)
    readme = work / "proofs" / "README.md"
    readme.write_text(readme.read_text().replace("$p^2$. | the statement |", "$p^2$. |"))

    assert DiagnosticCode.CERTIFICATE_COVERAGE_MISSING in diagnostic_codes(work)


TOR_CARDS = ("E-HAT-3.A-2", "E-HAT-3.A-6")


def test_the_two_tor_cards_are_certified_for_every_abelian_group() -> None:
    """Issue #142's two cards, declared on the site's own path.

    Issue #142's lesson stands: the rows that prove a claim of these cards keep
    saying `part`, and a card whose statement is only partly covered stays a
    draft. What changes here is issue #134 — the row that covers each statement
    is the lean-categories declaration proved for an arbitrary abelian group
    `A`, not a row about a finitely generated stage. `certificates.status` is
    the call the catalog's `status` column is built from, so this is the answer
    the page states.
    """
    registry = certificates.load(ROOT / "proofs")

    for card_id in TOR_CARDS:
        entries = registry[card_id]
        assert entries
        whole = [entry for entry in entries if entry.covers == certificates.THE_STATEMENT]
        assert whole, card_id
        assert all(entry.file.startswith(certificates.LEAN_CATEGORIES) for entry in whole), card_id
        assert any(entry.covers == certificates.PART for entry in entries), card_id
        assert certificates.status("draft", entries) == "certified", card_id


def test_every_certificate_row_of_the_registry_says_what_it_proves() -> None:
    """The rows the site reads are the rows that name their claim.

    `qualc check` fails on an unnamed row; this reads the same registry without
    the corpus, so a row that stopped naming its claim says so here first.
    """
    registry = certificates.load(ROOT / "proofs")

    assert registry
    unnamed = {
        (card_id, entry.file)
        for card_id, entries in registry.items()
        for entry in entries
        if entry.covers not in certificates.COVERS
    }

    assert unnamed == set()


@pytest.mark.parametrize("suffix", ("html", "qmd"))
def test_audit_history_stays_private(built: Path, suffix: str) -> None:
    expected = [
        ("source-checked", "claude", "2026-02-11", "The statement was compared with the printed exercise."),
        ("solution-written", "claude", "2026-02-12", None),
    ]
    cards = ("P-DRAFT-ONE", "P-REVIEWED-ONE", "P-PART-ONE", "P-CERTIFIED-ONE")
    with sqlite3.connect(built.parents[1] / "catalog.sqlite") as con:
        for card_id in cards:
            assert con.execute(
                "select event, actor, date, note from card_audit where card_id = ? order by ordinal",
                (card_id,),
            ).fetchall() == expected

    private_tokens = (
        "Audit trail",
        "audit-events",
        "source-checked",
        "solution-written",
        "claude",
        "2026-02-11",
        "2026-02-12",
        "11 February 2026",
        "12 February 2026",
        "The statement was compared with the printed exercise.",
    )
    root = built if suffix == "html" else built.parent
    for card_id in cards:
        text = page(root, f"tag/{card_id}.{suffix}")
        for token in private_tokens:
            assert token not in text, f"{card_id}.{suffix} exposes {token!r}"
        if suffix == "qmd":
            assert "audit" not in yaml.safe_load(text.split("---\n", 2)[1])
        assert "The corresponding assertion for groups of prime-cubed order is false." in flat(text)


def test_collection_and_home_do_not_publish_completion_counts(built: Path) -> None:
    for suffix, root in (("html", built), ("qmd", built.parent)):
        collection = page(root, f"source/SRC-STATUS-SHEET.{suffix}")
        home = flat(page(root, f"index.{suffix}"))
        assert 'status-count' not in collection
        assert 'data-status=' not in collection
        assert 'data-pagefind-meta="worked:' not in collection
        assert 'carry a written solution' not in home
        for phrase in ("are certified", "are reviewed", "are drafts"):
            assert phrase not in home
        if suffix == "qmd":
            assert "review" not in yaml.safe_load(collection.split("---\n", 2)[1])
    with sqlite3.connect(built.parents[1] / "catalog.sqlite") as con:
        assert dict(con.execute("select status, count(*) from cards where kind='problem' group by status")) == {
            "certified": 1, "reviewed": 1, "draft": 4,
        }


def test_a_certificate_table_naming_a_missing_file_is_a_corpus_error(tmp_path: Path) -> None:
    work = _repo(tmp_path)
    (work / "proofs" / "cards" / "CertifiedOne.lean").unlink()

    assert DiagnosticCode.CERTIFICATE_FILE_MISSING in diagnostic_codes(work)


def test_a_certificate_table_naming_an_absent_card_is_a_corpus_error(tmp_path: Path) -> None:
    work = _repo(tmp_path)
    readme = work / "proofs" / "README.md"
    readme.write_text(readme.read_text().replace("| `P-CERTIFIED-ONE` |", "| `P-NOT-A-CARD` |"))

    assert DiagnosticCode.CERTIFICATE_CARD_UNKNOWN in diagnostic_codes(work)


REGISTRY_README = """# Proof artifacts

## 1. Group lemmas proved in Lean

| File | Card | What it proves | Covers |
| --- | --- | --- | --- |
| `cards/One.lean` | `P-ONE`, `-TWO` | two cards of one source | the statement |
| `cards/Three.lean` | `E-ONE` | one more | part |

## 2. Exact finite computations: Sage chain complexes, GAP groups

`cards/Four.sage`, run on the Sage development image:

| Card | Chain complex checked | Parameter range | Covers |
| --- | --- | --- | --- |
| `E-THREE` | the displayed complex | $n\\le6$ | part |

## 6. Expository repairs with no certificate

| Card | What the repair does | Backing |
| --- | --- | --- |
| `P-FOUR` | rewrites a closing step | checked in `cards/One.lean` |
"""


def test_the_registry_reads_the_two_certificate_sections_and_nothing_else(tmp_path: Path) -> None:
    """Both certificate table shapes, the `-TWO` shorthand, and section 6's exclusion.

    Section 2's second table carries no file column: the file is the one its
    paragraph names. Section 6's table names a certificate file while saying no
    certificate exists for its cards, so reading it would certify a card on the
    strength of a sentence saying the opposite. The `Covers` cell is read with
    the row, and the two cards of `P-ONE`'s row are certified while `E-ONE` is
    not.
    """
    (tmp_path / "cards").mkdir()
    (tmp_path / "README.md").write_text(REGISTRY_README)

    registry = certificates.load(tmp_path)

    assert registry == {
        "P-ONE": (certificates.Certificate("proofs/cards/One.lean", "Lean", certificates.THE_STATEMENT),),
        "P-TWO": (certificates.Certificate("proofs/cards/One.lean", "Lean", certificates.THE_STATEMENT),),
        "E-ONE": (certificates.Certificate("proofs/cards/Three.lean", "Lean", certificates.PART),),
        "E-THREE": (certificates.Certificate("proofs/cards/Four.sage", "exact Sage", certificates.PART),),
    }
    assert certificates.status("draft", registry["P-ONE"]) == "certified"
    assert certificates.status("draft", registry["E-ONE"]) == "draft"


def test_a_repository_without_a_proofs_directory_certifies_nothing(tmp_path: Path) -> None:
    assert certificates.load(tmp_path) == {}
    assert certificates.status("draft", ()) == "draft"
    assert certificates.status("reviewed", ()) == "reviewed"


def test_only_a_row_that_covers_the_statement_certifies(tmp_path: Path) -> None:
    """The one rule #142 added: part rows and whole rows are read differently."""
    part = (certificates.Certificate("proofs/cards/One.lean", "Lean", certificates.PART),)
    whole = (certificates.Certificate("proofs/cards/One.lean", "Lean", certificates.THE_STATEMENT),)

    assert certificates.status("draft", part) == "draft"
    assert certificates.status("reviewed", part) == "reviewed"
    assert certificates.status("draft", part + whole) == "certified"


def test_the_crawl_passes_the_built_site(built: Path) -> None:
    result = crawl(built)
    assert not result.broken
    assert (built / "tag" / "P-CERTIFIED-ONE.html").resolve() in result.seen



LINK_README = """# Proof artifacts

## 1. Group lemmas proved in Lean

| File | Card | What it proves | Covers |
| --- | --- | --- | --- |
| <https://github.com/dzackgarza/new-qual-site/blob/16c09abaa4/proofs/cards/One.lean> | `P-ONE` | one card, its file at a named commit of this repository | the statement |
"""


def test_the_registry_reads_a_link_row(tmp_path: Path) -> None:
    """A section 1 row may be a link: the file at a named commit of this repository.

    A Lean certificate is a link to a file at a named commit of this
    repository or to a declaration on lean-categories main; the registry
    reads it as one and keeps the Sage and GAP rows as the paths they
    still are.
    """
    (tmp_path / "README.md").write_text(LINK_README)

    registry = certificates.load(tmp_path)

    assert registry == {
        "P-ONE": (
            certificates.Certificate(
                "https://github.com/dzackgarza/new-qual-site/blob/16c09abaa4/proofs/cards/One.lean",
                "Lean",
                certificates.THE_STATEMENT,
            ),
        )
    }


def test_one_real_row_of_section_one_links_its_file_at_the_named_commit() -> None:
    """The check reads one real row: `P-FHW1-01`'s, the registry's own first.

    The row is the one at the head of section 1, and its link names the file at
    commit `16c09abaa4` — the commit the migration into lean-categories reads
    and the one this repository keeps the certificates readable at. The target
    exists in this clone's own history, so the check passes on it here and in
    any checkout that carries the history.
    """
    registry = certificates.load(ROOT / "proofs")
    entry = registry["P-FHW1-01"][0]

    assert entry.file == "https://github.com/dzackgarza/new-qual-site/blob/16c09abaa4/proofs/cards/FieldHomework1.lean"
    assert certificates.exists(ROOT, entry.file)


def test_a_row_linking_a_file_the_named_commit_does_not_carry_is_an_error() -> None:
    """A link to a file at a named commit that is not there fails the check.

    The commit is real and the directory is right; only the file is wrong, which
    is the shape a typo in a row produces.
    """
    assert not certificates.exists(
        ROOT,
        "https://github.com/dzackgarza/new-qual-site/blob/16c09abaa4/proofs/cards/Nope.lean",
    )


def test_a_declaration_on_lean_category_main_is_checked_over_http(monkeypatch: pytest.MonkeyPatch) -> None:
    """The lean-categories form is checked by asking its main.

    A declaration on `dzackgarza/lean-categories` main lives in another
    repository, so the check follows the link over HTTP: the target answers 200
    when it exists and 404 when it does not. Both answers are stubbed here, so
    the test says what the check does with each and nothing about today's
    network.
    """

    class Response:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

    def reachable(url, **_):
        return Response()

    monkeypatch.setattr(urllib.request, "urlopen", reachable)
    assert certificates.exists(
        ROOT,
        "https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Algebra/AssociatedGraded.lean",
    )

    def missing(url, **_):
        raise urllib.error.HTTPError(url, 404, "Not Found", None, None)

    monkeypatch.setattr(urllib.request, "urlopen", missing)
    assert not certificates.exists(
        ROOT,
        "https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Algebra/Nope.lean",
    )


def test_a_proof_reference_links_a_certificate_url() -> None:
    """A Lean certificate that is a link is linked as one, not as a local file.

    The relative-URL form the status line builds for the Sage and GAP files
    would mangle a `https://` certificate into a broken relative path, so a link
    certificate is emitted as the URL it is.
    """
    url = "https://github.com/dzackgarza/new-qual-site/blob/16c09abaa4/proofs/cards/One.lean"
    meta = {"certificates": [{"file": url, "tool": "Lean"}]}

    line = static_site._proof_references(meta, Path("tag/P-ONE.html"))

    assert f'<a href="{url}"><code>{url}</code></a>' in line
    assert "../../../" not in line


def test_a_proof_reference_states_partial_coverage() -> None:
    """A draft with certificates is not certified, and the line says why.

    Listing the files under the word `Draft` alone would read as though they had
    settled the card; the line says that they cover part of the statement.
    """
    meta = {
        "certificates": [{"file": "proofs/cards/One.lean", "tool": "Lean", "covers": "part"}],
    }

    line = static_site._proof_references(meta, Path("tag/P-ONE.html"))

    assert "data-status" not in line
    assert "(part of the statement)" in line
    assert 'href="../proofs/cards/One.lean"' in line
