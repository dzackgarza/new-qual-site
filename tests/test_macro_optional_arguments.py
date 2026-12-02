r"""Declared macro parameters travel with the replacement body.

`\surjectsvia` is declared `\newcommand{\surjectsvia}[2][]{...}`: two parameters,
the first optional and empty by default. Reading only the body lost that, so the
mirror handed MathJax two mandatory parameters, and `\surjectsvia{\exp}` rendered
with `\exp` below the arrow and a bare `(` above it, while the same source under
the author's preamble renders `\exp` above the arrow (#164). The declaration, not
the body alone, is what both renderers need.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import sync_macros
from qualc.emit import mathjax_header, tex_preamble

BODY = r"\xrightarrow[#1]{#2} { \mathrel{\mkern-16mu}\rightarrow }\,"
DECLARATION = "\\newcommand{\\surjectsvia}[2][]{" + BODY + "}\n"


def test_the_optional_parameter_is_read_off_the_declaration() -> None:
    assert sync_macros.definitions(DECLARATION)["surjectsvia"] == [BODY, 2, ""]


def test_a_macro_without_an_optional_parameter_is_its_body() -> None:
    assert sync_macros.definitions("\\newcommand{\\dd}{\\mathrm{d}}\n")["dd"] == "\\mathrm{d}"


def test_the_emitted_preamble_declares_the_optional_parameter() -> None:
    assert tex_preamble({"\\surjectsvia": [BODY, 2, ""]}) == (
        "\\newcommand{\\surjectsvia}[2][]{" + BODY + "}"
    )


def test_mathjax_receives_the_optional_default() -> None:
    header = mathjax_header({"\\surjectsvia": [BODY, 2, ""]})
    match = re.search(r"macros: (\{.*?\}), inlineMath", header)
    assert match is not None, "the header must embed the macros JSON"
    assert json.loads(match.group(1))["surjectsvia"] == [BODY, 2, ""]


ADDBASE_BODY = r"{ {}_{pt} }"
ADDBASE_DECLARATION = r"\newcommand{\addbase}[1]{{ {}_{pt} }}"


def test_a_used_macro_keeps_its_declared_mandatory_arity(tmp_path: Path) -> None:
    script = tmp_path / "tools" / "sync_macros.py"
    script.parent.mkdir()
    shutil.copy(Path(__file__).parents[1] / "tools" / "sync_macros.py", script)
    home = tmp_path / "home"
    preamble = home / ".pandoc" / "styles" / "dzg-macros.sty"
    preamble.parent.mkdir(parents=True)
    preamble.write_text(
        "\n".join(
            [
                ADDBASE_DECLARATION,
                r"\newcommand{\dependent}{D}",
                r"\newcommand{\withbase}{\dependent}",
                r"\newcommand{\unused}{U}",
            ]
        )
        + "\n"
    )
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "note.md").write_text(r"$\addbase{A}$ and $\withbase$" + "\n")
    (tmp_path / "wiki").mkdir()
    vocabulary = tmp_path / "vocabularies"
    vocabulary.mkdir()

    completed = subprocess.run(
        [sys.executable, str(script)],
        cwd=tmp_path,
        env={**os.environ, "HOME": str(home)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    macros = json.loads((vocabulary / "macros.json").read_text())
    assert macros == {
        "\\addbase": [ADDBASE_BODY, 1],
        "\\dependent": "D",
        "\\withbase": "\\dependent",
    }
    addbase = {"\\addbase": macros["\\addbase"]}
    assert tex_preamble(addbase) == ADDBASE_DECLARATION
    header = mathjax_header(addbase)
    match = re.search(r"macros: (\{.*?\}), inlineMath", header)
    assert match is not None, "the header must embed the macros JSON"
    assert json.loads(match.group(1))["addbase"] == [ADDBASE_BODY, 1]


def test_supported_declaration_forms_keep_their_declared_counts() -> None:
    defined = sync_macros.definitions(
        "\\def\\base#1#2{{ {}_{pt} }}\n"
        "\\DeclarePairedDelimiter\\qty{(}{)}\n"
    )
    assert defined["base"] == [ADDBASE_BODY, 2]
    assert defined["qty"] == [r"\left( #1 \right)", 1]

    macros = {"\\base": defined["base"], "\\qty": defined["qty"]}
    assert tex_preamble(macros) == (
        "\\newcommand{\\base}[2]{{ {}_{pt} }}\n"
        "\\newcommand{\\qty}[1]{\\left( #1 \\right)}"
    )
    match = re.search(r"macros: (\{.*?\}), inlineMath", mathjax_header(macros))
    assert match is not None, "the header must embed the macros JSON"
    assert json.loads(match.group(1)) == {
        "base": [ADDBASE_BODY, 2],
        "qty": [r"\left( #1 \right)", 1],
    }
