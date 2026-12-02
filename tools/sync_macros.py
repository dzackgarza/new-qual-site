#!/usr/bin/env python3
r"""Regenerate vocabularies/macros.json from the author's pandoc preamble.

Only the macros the authored text actually uses, plus whatever those expand into.
`_macros.html` is included in every document the build emits, so the used set is read
from `wiki/` as well as `corpus/`; narrowing it to `corpus/` left every macro a wiki page
uses undefined, and an undefined macro renders as red literal text without raising a
MathJax error.

The result is committed, so a build never reaches outside this repository.

`PREAMBLE` is the package the author's own LaTeX pipeline loads for macros:
`dzg-macros.sty` from the pandoc-config repository, exposed at `~/.pandoc`. It
`\input`s `tier1-mathjax-simple`, `tier2-mathjax-args`, `tier3-tex-complex`,
`tier4-preamble`, `categories`, `spectral` and `tikz-macros` in that order, found
through `TEXINPUTS` in `styles/macros/` (`SEARCH_PATH`). It is read the way LaTeX
reads it, because every shortcut here has already cost the site a macro:

  * `\input` is expanded in place, from the search path, so every tier is seen
    and in the order LaTeX sees them. Reading one macro file by name missed
    `\qty` and `\one` when they lived in another.
  * a later definition replaces an earlier one, `\renewcommand` included.
    `latexmacs.tex` defines `\too` with one argument and then renews it with
    none; keeping the first put `\xrightarrow` under a `\too` that the corpus
    writes 57 times without an argument.
  * `\DeclareMathOperator{\Aut}{Aut}` is a definition, and reads as
    `\operatorname{Aut}`. 63 of the preamble's operators are declared that way.
  * a `%` starts a comment, and nothing after it is a definition. `\exp` and
    `\perp` are only ever defined in commented-out lines, in terms of `\oldexp`
    and `\oldperp` that nothing defines; taking those definitions broke 82
    corpus sites that mean MathJax's own `\exp` and `\perp`.
  * the preamble targets LaTeX, and MathJax is the smaller language. A body may
    use a primitive MathJax has no equivalent for, and MathJax fails the whole
    expression rather than the primitive. `TEX_ONLY` drops those; the preamble
    stays correct for the LaTeX pipeline that also reads it.

Keys carry the leading backslash, which is the name `qualc build` wants:
`mathjax_header` rejects anything else. Every supported declaration with
parameters carries its explicit count and optional default as `[body, count]`
or `[body, count, default]`.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREAMBLE = Path.home() / ".pandoc" / "styles" / "dzg-macros.sty"
SEARCH_PATH = (PREAMBLE.parent / "macros",)

COMMENT_RE = re.compile(r"(?<!\\)%.*")
INPUT_RE = re.compile(r"\\input\{([^}]+)\}")
# The optional groups are LaTeX's argument count and default first argument.
# Both are captured: a declaration with a default has an optional parameter, and
# a macro so declared is not its body alone. `\surjectsvia` is `[2][]`, and
# reading only the body gave MathJax two mandatory parameters (#164).
COMMAND_RE = re.compile(
    r"\\(?:(?:re)?newcommand|providecommand)\*?\s*\{?\\([A-Za-z]+)\}?\s*(?:\[(\d+)\])?(?:\[([^\]]*)\])?\s*\{"
)
OPERATOR_RE = re.compile(r"\\DeclareMathOperator\*?\s*\{?\\([A-Za-z]+)\}?\s*\{")
# mathtools' `\DeclarePairedDelimiter\qty{(}{)}` defines `\qty{x}` as the scaled
# pair around its argument, which MathJax writes with `\left` and `\right`.
PAIRED_RE = re.compile(
    r"\\DeclarePairedDelimiter\s*\{?\\([A-Za-z]+)\}?\s*\{([^{}]*)\}\s*\{([^{}]*)\}"
)
# `\def` is a definition too. The preamble writes three macros with it, and the
# corpus uses two of them, so `\rising{n}{k}` and `\falling{2n}{n}` reached the
# page as red source. The parameter markers sit between the name and the body.
DEF_RE = re.compile(r"\\def\s*\\([A-Za-z]+)\s*((?:#[1-9])*)\s*\{")
# A card's front-matter title is stored cut short at an ellipsis, and the cut
# lands mid-name often enough to matter: `$\sq…` is `\sqrt` and `\I…` is `\Im`.
# The committed vocabulary carried `\sq` and `\I` because of it. `[A-Za-z]` is
# in the lookahead so a failed test cannot be satisfied by a shorter name.
MACRO_USE_RE = re.compile(r"\\([A-Za-z]+)(?![A-Za-z\u2026])")
# Paragraph-mode glue. MathJax has no `\hfill`, and `\qed` is written with one.
TEX_ONLY = re.compile(r"\\hfill\b")

# Preamble definitions MathJax cannot render, under the definition to use
# instead. A body reaching MathJax with a construct it does not implement
# renders as a red error box, not as a fallback, so the substitution has to
# happen here rather than at the page.
#
# `\contradiction` is stmaryrd's `\lightning`, which MathJax lacks. U+21AF
# DOWNWARDS ZIGZAG ARROW is the same sign. `\bigast` sizes `\ast` with `\text`
# and `\Large`, and MathJax's `\text` reads neither; `\Large` in math mode is
# the same glyph size.
#
# `\one` and `\indic` are built on `\mathbbm`, declared from `bbm.sty`; the
# blackboard-bold digit is U+1D7D9. `\mapsfrom` reflects `\mapsto` with
# `graphicx`, and draws U+21A4. `\varinjlim` and `\varprojlim` are renewed over
# the amsmath originals in terms of `\varlim@` and `\nmlimits@`, which are
# amsmath's own internals: MathJax already provides both, so its versions
# stand. `\fps` is written with stmaryrd's `\llbracket` and `\rrbracket`, which
# are U+27E6 and U+27E7. `\envlist` is vertical glue with no mathematics in it.
UNRENDERABLE = {
    "bigast": "\\mathop{\\Large\\ast}",
    "contradiction": "\\mathord{\\unicode{x21AF}}",
    "one": "{\\unicode{x1D7D9}}",
    "indic": "{\\unicode{x1D7D9}}\\left[#1\\right]",
    "mapsfrom": "\\mathrel{\\unicode{x21A4}}",
    "fps": "{\\unicode{x27E6} #1 \\unicode{x27E7}}",
    "envlist": "",
}

# Preamble macros that renew an amsmath original in terms of amsmath's own
# internals. MathJax carries the originals, so its definitions are left to
# stand: naming them here would define each macro as itself.
NATIVE = frozenset({"varinjlim", "varprojlim"})

USED_IN = ("corpus", "wiki")


def _find_input(including: Path, filename: str, search: tuple[Path, ...]) -> Path:
    beside = including.parent / filename
    if beside.is_file():
        return beside
    for directory in search:
        found = sorted(directory.rglob(filename))
        if len(found) > 1:
            raise FileExistsError(
                f"{including}: \\input{{{filename}}} is ambiguous under {directory}: {', '.join(map(str, found))}"
            )
        if found:
            return found[0]
    raise FileNotFoundError(
        f"{including}: \\input{{{filename}}} is on no search path: {', '.join(map(str, (including.parent, *search)))}"
    )


def preamble_text(
    path: Path, search: tuple[Path, ...], seen: frozenset[Path] = frozenset()
) -> str:
    """The preamble with its comments dropped and its `\\input` files spliced in.

    An `\\input` name is looked up beside the including file, then anywhere under
    each `search` directory, as a `TEXINPUTS` entry ending in `//` does. A name
    found nowhere, or twice under one directory, is an error, not a guess.
    """
    text = "\n".join(COMMENT_RE.sub("", line) for line in path.read_text().splitlines())
    out, cut = [], 0
    for match in INPUT_RE.finditer(text):
        name = match.group(1)
        child = _find_input(
            path, name if name.endswith(".tex") else name + ".tex", search
        )
        out.append(text[cut : match.start()])
        if child not in seen:
            out.append(preamble_text(child, search, seen | {path}))
        cut = match.end()
    out.append(text[cut:])
    return "".join(out)


def group_at(text: str, start: int) -> str:
    """The body of the brace group whose opening brace sits just before `start`."""
    depth, at = 1, start
    while at < len(text) and depth:
        if text[at] == "\\":
            at += 2
            continue
        depth += (text[at] == "{") - (text[at] == "}")
        at += 1
    return text[start : at - 1]


def definitions(text: str) -> dict[str, str | list]:
    """Every macro the preamble defines, under the definition that survives.

    A declaration with parameters is returned as `[body, parameters]`, or as
    `[body, parameters, default]` when its first parameter is optional. A
    declaration without parameters is its body alone. The declaration supplies
    these counts: `\\addbase` consumes one parameter without writing `#1` in its
    replacement body, and `\\surjectsvia` declares an optional first parameter.
    """
    found: list[tuple[int, str, str | list]] = []
    for match in COMMAND_RE.finditer(text):
        body = group_at(text, match.end())
        count, default = match.group(2), match.group(3)
        if default is not None and count is None:
            raise ValueError(
                f"\\{match.group(1)}: a default argument without a parameter count"
            )
        entry: str | list = body
        if count is not None and int(count):
            entry = [body, int(count)] if default is None else [body, int(count), default]
        found.append((match.start(), match.group(1), entry))
    for match in OPERATOR_RE.finditer(text):
        found.append(
            (
                match.start(),
                match.group(1),
                f"\\operatorname{{{group_at(text, match.end())}}}",
            )
        )
    for match in DEF_RE.finditer(text):
        body = group_at(text, match.end())
        parameters = match.group(2)
        entry = [body, parameters.count("#")] if parameters else body
        found.append((match.start(), match.group(1), entry))
    for match in PAIRED_RE.finditer(text):
        found.append(
            (
                match.start(),
                match.group(1),
                [f"\\left{match.group(2)} #1 \\right{match.group(3)}", 1],
            )
        )
    return {name: body for _, name, body in sorted(found)}


def body_of(entry: str | list) -> str:
    """The replacement text of a definition, which may carry declared parameters."""
    return entry[0] if isinstance(entry, list) else entry


def main() -> int:
    if not PREAMBLE.is_file():
        print(f"preamble not found: {PREAMBLE}", file=sys.stderr)
        return 1
    defined = definitions(preamble_text(PREAMBLE, SEARCH_PATH))

    used: set[str] = set()
    for where in USED_IN:
        source = ROOT / where
        if not source.is_dir():
            raise FileNotFoundError(f"authored source directory missing: {source}")
        for path in source.rglob("*.md"):
            used |= set(MACRO_USE_RE.findall(path.read_text()))

    frontier, keep = used & defined.keys(), {}
    while frontier:  # a macro may be defined in terms of another
        name = frontier.pop()
        keep[name] = defined[name]
        frontier |= {
            n
            for n in MACRO_USE_RE.findall(body_of(defined[name]))
            if n in defined and n not in keep
        }

    macros: dict[str, str | list] = {}
    for name, entry in sorted(keep.items()):
        if name in NATIVE:
            continue
        replacement = UNRENDERABLE.get(name, body_of(entry))
        body = TEX_ONLY.sub("", replacement).strip()
        macros["\\" + name] = [body, *entry[1:]] if isinstance(entry, list) else body
    mirror = ROOT / "vocabularies" / "macros.json"
    text = json.dumps(macros, indent=2, ensure_ascii=False) + "\n"
    if "--check" in sys.argv[1:]:
        if mirror.read_text() != text:
            print(
                f"{mirror.relative_to(ROOT)} differs from {PREAMBLE}: run `uv run python tools/sync_macros.py`",
                file=sys.stderr,
            )
            return 1
        return 0
    mirror.write_text(text)
    print(f"{len(macros)} macros used by {' and '.join(USED_IN)}, from {PREAMBLE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
