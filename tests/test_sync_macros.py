r"""Reading the author's preamble the way LaTeX reads it.

The fixture has the shape of pandoc-config's `styles/dzg-macros.sty`, which
`\input`s its tiers from `styles/macros/` through `TEXINPUTS`. Each line stands
for a macro the
previous sync got wrong: `\too` was frozen at its first definition and took an
argument the corpus never gives it, `\qty` and `\one` were invisible because
they live in a file `latexmacs*.tex` does not glob, `\Aut` and the 62 other
declared operators were not recognised as definitions at all, and `\exp` was
read out of a commented-out line, in terms of an `\oldexp` nothing defines. The
preamble is not in this repository, so the fixture carries the lines rather
than the path.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import sync_macros
from sync_macros import definitions, preamble_text

LATEXMACS = r"""
\newcommand{\too}[1]{{\xrightarrow{#1}}}
\DeclareMathOperator{\Aut}{Aut}
%\newcommand{\exp}[1]{\oldexp\qty{#1}}
\newcommand{\RM}[1]{%
  \MakeUppercase{\romannumeral #1}%
}
\renewcommand{\too}[0]{\longrightarrow}
\def\falling#1#2{ \qty{#1}_{ (#2) }}
"""

PREAMBLE_COMMON = r"""
\newcommand{\one}[0]{\mathbbm{1}}
\DeclarePairedDelimiter\qty{(}{)}
\providecommand{\mapsfrom}{\mathrel{\reflectbox{\ensuremath{\mapsto}}}}
\input{latexmacs}
"""

PREAMBLE = r"""
\input{preamble_common}
\newcommand{\divides}{\bigm|}
"""


def fixture(tmp_path: Path) -> tuple[Path, tuple[Path, ...]]:
    macros = tmp_path / "macros"
    macros.mkdir()
    (macros / "latexmacs.tex").write_text(LATEXMACS)
    (macros / "preamble_common.tex").write_text(PREAMBLE_COMMON)
    (tmp_path / "dzg-macros.sty").write_text(PREAMBLE)
    return tmp_path / "dzg-macros.sty", (macros,)


def test_the_preamble_is_read_as_latex_reads_it(tmp_path: Path) -> None:
    defined = definitions(preamble_text(*fixture(tmp_path)))

    # `\renewcommand` is a definition and it comes last, so it is the one that
    # survives -- with no argument, which is how all 57 corpus sites write it.
    assert defined["too"] == r"\longrightarrow"
    # Reached only by following `\input` from the entry file, twice over.
    assert defined["one"] == r"\mathbbm{1}"
    # A mathtools paired delimiter and a `\providecommand` are definitions too:
    # reading neither left 702 `\qty` sites and every `\mapsfrom` undefined.
    assert defined["qty"] == [r"\left( #1 \right)", 1]
    assert defined["mapsfrom"] == r"\mathrel{\reflectbox{\ensuremath{\mapsto}}}"
    # A declared operator is a definition, and this is what it means.
    assert defined["Aut"] == r"\operatorname{Aut}"
    # A body that runs past its line, held together by the `%` line joiners.
    assert defined["RM"] == ["\n  \\MakeUppercase{\\romannumeral #1}\n", 1]
    # Commented out upstream: taking it would define `\exp` as `\oldexp`, which
    # nothing defines, over the top of the `\exp` MathJax already has.
    assert "exp" not in defined
    assert defined["divides"] == r"\bigm|"
    # `\def` defines too. The preamble writes three macros that way and the
    # corpus uses two of them, so reading only `\newcommand` left them undefined
    # and MathJax printed `\falling{2n}{n}` as its own source.
    assert defined["falling"] == [r" \qty{#1}_{ (#2) }", 2]


def test_an_input_on_no_search_path_is_an_error(tmp_path: Path) -> None:
    entry = tmp_path / "dzg-macros.sty"
    entry.write_text("\\input{tier1-mathjax-simple}\n")

    with pytest.raises(FileNotFoundError):
        preamble_text(entry, (tmp_path / "macros",))


@pytest.mark.parametrize("missing", ["corpus", "wiki"])
def test_sync_requires_both_authored_trees(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, missing: str
) -> None:
    preamble = tmp_path / "dzg-macros.sty"
    preamble.write_text(r"\newcommand{\foo}{x}" + "\n")
    for name in ("corpus", "wiki"):
        if name != missing:
            directory = tmp_path / name
            directory.mkdir()
            (directory / "note.md").write_text(r"$\foo$" + "\n")
    vocabulary = tmp_path / "vocabularies"
    vocabulary.mkdir()
    mirror = vocabulary / "macros.json"
    mirror.write_text('{"\\\\foo": "old"}\n')
    monkeypatch.setattr(sync_macros, "ROOT", tmp_path)
    monkeypatch.setattr(sync_macros, "PREAMBLE", preamble)
    monkeypatch.setattr(sync_macros, "SEARCH_PATH", ())

    with pytest.raises(FileNotFoundError, match=missing):
        sync_macros.main()
    assert mirror.read_text() == '{"\\\\foo": "old"}\n'
