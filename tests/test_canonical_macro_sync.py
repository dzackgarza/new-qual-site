from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from playwright.sync_api import sync_playwright
from qualc.emit import mathjax_header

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
\newcommand{\defaultdep}{D}
\newcommand{\optionaldep}[1][\defaultdep]{#1}
\newcommand{\leftdelim}{\lvert}
\newcommand{\rightdelim}{\rvert}
\DeclarePairedDelimiter{\pair}{\leftdelim}{\rightdelim}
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
    (macros / "mathjax-full-sources.txt").write_text("fixture.tex\n")
    (macros / "fixture.tex").write_text(declarations)
    (pandoc / "styles" / "dzg-macros.sty").write_text("\\input{fixture}\n")
    (tmp_path / "tools").mkdir()
    script = tmp_path / "tools" / "sync_macros.py"
    shutil.copy(ROOT / "tools" / "sync_macros.py", script)
    (tmp_path / "corpus").mkdir()
    (tmp_path / "corpus" / "note.md").write_text(
        r"$\limfoo \foo \dependent \renewed \optional \optionaldep \pair{x} \bqty{G:H} \Bqty{K:k} \fps{t}$"
        + "\n"
    )
    (tmp_path / "wiki").mkdir()
    vocabulary = tmp_path / "vocabularies"
    vocabulary.mkdir()
    (vocabulary / "macros.json").write_text('{"\\\\preserved": "definition"}\n')
    (vocabulary / "paired-delimiters.json").write_text(
        '{"\\\\preservedpair": ["(", ")"]}\n'
    )
    return home, script


def canonical_bytes(home: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(home)): path.read_bytes()
        for path in (home / ".pandoc").rglob("*")
        if path.is_file()
        and ".venv" not in path.parts
        and ".git" not in path.parts
        and path != home / ".pandoc" / "uv.lock"
    }


def run_sync(
    tmp_path: Path, home: Path, script: Path, check: bool = False
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *(["--check"] if check else [])],
        cwd=tmp_path,
        env={**os.environ, "HOME": str(home)},
        capture_output=True,
        text=True,
        check=False,
    )


def test_canonical_tex_semantics_reach_the_site_mirror(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, DECLARATIONS)
    before = canonical_bytes(home)

    result = run_sync(tmp_path, home, script)

    assert canonical_bytes(home) == before
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads((tmp_path / "vocabularies" / "macros.json").read_text()) == {
        "\\limfoo": "\\operatorname*{limfoo}",
        "\\foo": "A",
        "\\dependent": "\\foo",
        "\\renewed": "B",
        "\\optional": ["#1", 1, "{a[b]}"],
        "\\defaultdep": "D",
        "\\optionaldep": ["#1", 1, "\\defaultdep"],
        "\\bqty": ["\\left[ #1 \\right]", 1],
        "\\Bqty": ["\\left\\{ #1 \\right\\}", 1],
        "\\fps": ["{\\unicode{x27E6} #1 \\unicode{x27E7}}", 1],
    }
    assert json.loads(
        (tmp_path / "vocabularies" / "paired-delimiters.json").read_text()
    ) == {
        "\\pair": ["\\lvert", "\\rvert"],
    }

    checked = run_sync(tmp_path, home, script, check=True)

    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert canonical_bytes(home) == before


def test_house_delimiters_are_mirrored_before_first_use(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, DECLARATIONS)
    (tmp_path / "corpus" / "note.md").write_text("$x$\n")

    result = run_sync(tmp_path, home, script)

    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads((tmp_path / "vocabularies" / "macros.json").read_text()) == {
        "\\bqty": ["\\left[ #1 \\right]", 1],
        "\\Bqty": ["\\left\\{ #1 \\right\\}", 1],
        "\\fps": ["{\\unicode{x27E6} #1 \\unicode{x27E7}}", 1],
    }
    assert json.loads(
        (tmp_path / "vocabularies" / "paired-delimiters.json").read_text()
    ) == {}


def test_sync_rejects_an_incomplete_declaration(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, "\\newcommand{\\broken}{abc\n")
    mirrors = [
        tmp_path / "vocabularies" / "macros.json",
        tmp_path / "vocabularies" / "paired-delimiters.json",
    ]
    before = [mirror.read_bytes() for mirror in mirrors]

    result = run_sync(tmp_path, home, script)

    assert result.returncode == 1, result.stdout + result.stderr
    assert [mirror.read_bytes() for mirror in mirrors] == before


def test_canonical_macros_render_with_their_tex_meanings(tmp_path: Path) -> None:
    home, script = prepare_sync(tmp_path, DECLARATIONS)
    result = run_sync(tmp_path, home, script)
    assert result.returncode == 0, result.stdout + result.stderr
    vocabulary = tmp_path / "vocabularies"
    macros = json.loads((vocabulary / "macros.json").read_text())
    pairs = json.loads((vocabulary / "paired-delimiters.json").read_text())
    header = mathjax_header(macros, pairs)
    cases = {
        "provided": [r"\foo", False],
        "renewed": [r"\renewed", False],
        "optional-default": [r"\optional", False],
        "optional-supplied": [r"\optional[x]", False],
        "limit-inline": [r"\limfoo_{n\to\infty}", False],
        "limit-display": [r"\limfoo_{n\to\infty}", True],
        "bqty": [r"\bqty{G:H}", False],
        "Bqty": [r"\Bqty{K:k}", False],
        "fps": [r"\fps{t}", False],
        "pair-fixed": [r"\pair{\frac{a}{b}}", False],
        "pair-star": [r"\pair*{\frac{a}{b}}", False],
        "pair-manual": [r"\pair[\Bigg]{\frac{a}{b}}", False],
    }
    body = "".join(
        f"<section><h2>{name}</h2><p>$${html.escape(source)}$$</p></section>"
        for name, (source, _) in cases.items()
    )
    document = (
        "<!doctype html><html><head>"
        + header
        + '<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml-full.js"></script>'
        + "</head><body>"
        + body
        + "</body></html>"
    )

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_content(document, wait_until="networkidle")
        rendered: dict[str, str] = page.evaluate(
            """async (cases) => {
              await MathJax.startup.promise;
              const result = {};
              for (const [name, [source, display]] of Object.entries(cases)) {
                result[name] = await MathJax.tex2mmlPromise(source, {display});
              }
              return result;
            }""",
            cases,
        )
        page.screenshot(path=str(tmp_path / "canonical-macros.png"), full_page=True)
        assert page.locator("mjx-merror").count() == 0
        browser.close()

    assert errors == []
    roots = {name: ET.fromstring(mml) for name, mml in rendered.items()}
    mml = "{http://www.w3.org/1998/Math/MathML}"
    text = {
        name: "".join("".join(root.itertext()).split())
        for name, root in roots.items()
    }
    assert text["provided"] == "A"
    assert text["renewed"] == "B"
    assert text["optional-default"] == "a[b]"
    assert text["optional-supplied"] == "x"
    assert roots["limit-inline"][0].tag == f"{mml}msub"
    assert roots["limit-inline"][0][0].text == "limfoo"
    assert roots["limit-display"][0].tag == f"{mml}munder"
    assert roots["limit-display"][0][0].text == "limfoo"
    assert roots["bqty"][0][0].text == "["
    assert roots["bqty"][0][-1].text == "]"
    assert roots["Bqty"][0][0].text == "{"
    assert roots["Bqty"][0][-1].text == "}"
    assert text["fps"] == "⟦t⟧"
    assert roots["pair-fixed"][0].tag == f"{mml}mo"
    assert roots["pair-fixed"][0].attrib["stretchy"] == "false"
    assert roots["pair-fixed"][-1].attrib["stretchy"] == "false"
    assert roots["pair-star"][0].tag == f"{mml}mrow"
    assert roots["pair-star"][0].attrib["data-mjx-texclass"] == "INNER"
    assert roots["pair-star"][0][0].attrib.get("stretchy") != "false"
    assert roots["pair-manual"][0][0].attrib["minsize"] == "2.470em"
    assert roots["pair-manual"][0][0].attrib["maxsize"] == "2.470em"
    assert roots["pair-manual"][-1][0].attrib["minsize"] == "2.470em"
    assert roots["pair-manual"][-1][0].attrib["maxsize"] == "2.470em"
