from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import sync_macros
from qualc.emit import mathjax_header, tex_preamble


def test_declared_arity_survives_the_mirror_and_both_renderers(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    preamble = tmp_path / "dzg-macros.sty"
    preamble.write_text(
        r"\newcommand{\addbase}[1]{{ {}_{pt} }}" "\n"
        r"\def\unused#1#2{#2}" "\n"
        r"\newcommand{\optional}[3][x]{#3}" "\n"
    )
    for name in ("corpus", "wiki"):
        directory = tmp_path / name
        directory.mkdir()
    (tmp_path / "wiki" / "note.md").write_text(
        r"$\addbase{a}\unused{a}{b}\optional{a}{b}$" "\n"
    )
    (tmp_path / "vocabularies").mkdir()
    monkeypatch.setattr(sync_macros, "ROOT", tmp_path)
    monkeypatch.setattr(sync_macros, "PREAMBLE", preamble)
    monkeypatch.setattr(sync_macros, "SEARCH_PATH", ())

    assert sync_macros.main() == 0
    macros = json.loads((tmp_path / "vocabularies" / "macros.json").read_text())
    assert macros[r"\addbase"] == ["{ {}_{pt} }", 1]
    assert tex_preamble(macros) == "\n".join((
        r"\newcommand{\addbase}[1]{{ {}_{pt} }}",
        r"\newcommand{\optional}[3][x]{#3}",
        r"\newcommand{\unused}[2]{#2}",
    ))
    match = re.search(r"macros: (\{.*?\}), inlineMath", mathjax_header(macros))
    assert match is not None
    assert json.loads(match.group(1)) == {
        "addbase": ["{ {}_{pt} }", 1],
        "optional": ["#3", 3, "x"],
        "unused": ["#2", 2],
    }
