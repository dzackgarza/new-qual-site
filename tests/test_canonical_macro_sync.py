from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANDOC = (Path.home() / ".pandoc" / "justfile").resolve().parent

DECLARATIONS = r"""
\DeclareMathOperator*{\limfoo}{limfoo}
\newcommand{\foo}{A}
\providecommand{\foo}{B}
\newcommand{\dependent}{\foo}
\newcommand{\renewed}{A}
\renewcommand{\renewed}{B}
\newcommand{\optional}[1][{a[b]}]{#1}
\newcommand{\bqty}[1]{\left[ #1 \right]}
\newcommand{\Bqty}[1]{\left\{ #1 \right\}}
\newcommand{\fps}[1]{\left\llbracket #1 \right\rrbracket}
"""


def prepare_sync(tmp_path: Path, declarations: str) -> tuple[Path, Path]:
    home = tmp_path / "home"
    pandoc = home / ".pandoc"
    (pandoc / "bin").mkdir(parents=True)
    shutil.copy(PANDOC / "bin" / "generate-mathjax-config.py", pandoc / "bin")
    shutil.copy(PANDOC / "pyproject.toml", pandoc)
    shutil.copy(PANDOC / "justfile", pandoc)
    macros = pandoc / "styles" / "macros"
    macros.mkdir(parents=True)
    (macros / "mathjax-sources.txt").write_text("fixture.tex\n")
    (macros / "fixture.tex").write_text(declarations)
    (pandoc / "styles" / "dzg-macros.sty").write_text("\\input{fixture}\n")
    (tmp_path / "tools").mkdir()
    script = tmp_path / "tools" / "sync_macros.py"
    shutil.copy(ROOT / "tools" / "sync_macros.py", script)
    (tmp_path / "corpus").mkdir()
    (tmp_path / "corpus" / "note.md").write_text(
        r"$\limfoo \foo \dependent \renewed \optional \bqty{G:H} \Bqty{K:k} \fps{t}$"
        + "\n"
    )
    (tmp_path / "wiki").mkdir()
    vocabulary = tmp_path / "vocabularies"
    vocabulary.mkdir()
    (vocabulary / "macros.json").write_text('{"\\\\preserved": "definition"}\n')
    return home, script


def run_sync(
    tmp_path: Path, home: Path, script: Path
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script)],
        cwd=tmp_path,
        env={**os.environ, "HOME": str(home)},
        capture_output=True,
        text=True,
        check=False,
    )


def test_canonical_tex_semantics_reach_the_site_mirror(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, DECLARATIONS)

    result = run_sync(tmp_path, home, script)

    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads((tmp_path / "vocabularies" / "macros.json").read_text()) == {
        "\\limfoo": "\\operatorname*{limfoo}",
        "\\foo": "A",
        "\\dependent": "\\foo",
        "\\renewed": "B",
        "\\optional": ["#1", 1, "{a[b]}"],
        "\\bqty": ["\\left[ #1 \\right]", 1],
        "\\Bqty": ["\\left\\{ #1 \\right\\}", 1],
        "\\fps": ["{\\unicode{x27E6} #1 \\unicode{x27E7}}", 1],
    }


def test_sync_rejects_an_incomplete_declaration(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, "\\newcommand{\\broken}{abc\n")
    mirror = tmp_path / "vocabularies" / "macros.json"
    before = mirror.read_bytes()

    result = run_sync(tmp_path, home, script)

    assert result.returncode == 1, result.stdout + result.stderr
    assert mirror.read_bytes() == before
