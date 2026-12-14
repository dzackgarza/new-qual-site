#!/usr/bin/env python3
"""Mirror used canonical pandoc-config macros for the self-contained site build."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from pydantic import RootModel

ROOT = Path(__file__).resolve().parent.parent
PANDOC = (Path.home() / ".pandoc" / "justfile").resolve().parent
FULL_MANIFEST = PANDOC / "styles" / "macros" / "mathjax-full-sources.txt"
MIRROR = ROOT / "vocabularies" / "macros.json"
PAIRED_MIRROR = ROOT / "vocabularies" / "paired-delimiters.json"
MACRO_USE = re.compile(r"\\([A-Za-z]+)(?![A-Za-z…])")
USED_IN = ("corpus", "wiki")
REQUIRED = frozenset({"bqty", "Bqty", "fps"})
NATIVE = frozenset({"varinjlim", "varprojlim"})

MacroValue = str | tuple[str, int] | tuple[str, int, str]
PairedDelimiter = tuple[str, str]
MacroModel = RootModel[dict[str, MacroValue]]
PairedDelimiterModel = RootModel[dict[str, PairedDelimiter]]


def canonical_projection(export: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            "uv",
            "run",
            "--frozen",
            "--project",
            str(PANDOC),
            str(PANDOC / "bin" / "generate-mathjax-config.py"),
            "--manifest",
            str(FULL_MANIFEST),
            "--mathjax3",
            "--out-dir",
            str(export),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def expansions(definition: MacroValue) -> tuple[str, ...]:
    if isinstance(definition, str):
        return (definition,)
    return (definition[0], *definition[2:3])


def authored_names() -> set[str]:
    used: set[str] = set()
    for directory in USED_IN:
        source = ROOT / directory
        if not source.is_dir():
            raise FileNotFoundError(f"authored source directory missing: {source}")
        for path in source.rglob("*.md"):
            used.update(MACRO_USE.findall(path.read_text()))
    return used


def project_used_macros(
    macros: dict[str, MacroValue],
    paired_delimiters: dict[str, PairedDelimiter],
) -> tuple[dict[str, MacroValue], dict[str, PairedDelimiter]]:
    collisions = macros.keys() & paired_delimiters.keys()
    if collisions:
        raise ValueError(f"ordinary and paired declarations collide: {sorted(collisions)}")
    missing = REQUIRED - macros.keys()
    if missing:
        raise ValueError(f"required house macros missing from canonical projection: {sorted(missing)}")

    pending = authored_names() | REQUIRED
    ordinary: dict[str, MacroValue] = {}
    paired: dict[str, PairedDelimiter] = {}
    while pending:
        name = pending.pop()
        if name in ordinary or name in paired:
            continue
        if name in macros:
            ordinary[name] = macros[name]
            components = expansions(macros[name])
        elif name in paired_delimiters:
            paired[name] = paired_delimiters[name]
            components = paired_delimiters[name]
        else:
            continue
        pending.update(MACRO_USE.findall("\n".join(components)))
    return ordinary, paired


def mirror_bytes(
    macros: dict[str, MacroValue], paired_delimiters: dict[str, PairedDelimiter]
) -> tuple[str, str]:
    ordinary = {
        "\\" + name: definition
        for name, definition in sorted(macros.items())
        if name not in NATIVE
    }
    paired = {"\\" + name: definition for name, definition in sorted(paired_delimiters.items())}
    return (
        json.dumps(ordinary, indent=2, ensure_ascii=False) + "\n",
        json.dumps(paired, indent=2, ensure_ascii=False) + "\n",
    )


def main() -> int:
    check = "--check" in sys.argv[1:]
    with tempfile.TemporaryDirectory(prefix="qual-macro-projection-") as directory:
        export = Path(directory)
        generated = canonical_projection(export)
        if generated.returncode:
            sys.stdout.write(generated.stdout)
            sys.stderr.write(generated.stderr)
            return generated.returncode
        macros = MacroModel.model_validate_json((export / "mathjax-macros.json").read_text()).root
        paired_delimiters = PairedDelimiterModel.model_validate_json(
            (export / "mathjax-paired-delimiters.json").read_text()
        ).root

    selected, selected_pairs = project_used_macros(macros, paired_delimiters)
    ordinary_text, paired_text = mirror_bytes(selected, selected_pairs)
    fresh = {MIRROR: ordinary_text, PAIRED_MIRROR: paired_text}
    if check:
        stale = [path.relative_to(ROOT) for path, text in fresh.items() if path.read_text() != text]
        if stale:
            print(f"{', '.join(map(str, stale))} differ from the canonical projection; run `uv run python tools/sync_macros.py`", file=sys.stderr)
            return 1
        return 0

    for path, text in fresh.items():
        path.write_text(text)
    print(f"{len(selected) - len(selected.keys() & NATIVE)} macros used by {' and '.join(USED_IN)}, from {FULL_MANIFEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
