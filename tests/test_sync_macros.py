from __future__ import annotations

from pathlib import Path

import pytest
from test_canonical_macro_sync import DECLARATIONS, prepare_sync, run_sync


@pytest.mark.parametrize("missing", ["corpus", "wiki"])
def test_sync_requires_both_authored_trees(tmp_path: Path, missing: str) -> None:
    home, script = prepare_sync(tmp_path, DECLARATIONS)
    (tmp_path / missing).rename(tmp_path / f"{missing}-absent")
    mirrors = [
        tmp_path / "vocabularies" / "macros.json",
        tmp_path / "vocabularies" / "paired-delimiters.json",
    ]
    before = [mirror.read_bytes() for mirror in mirrors]

    result = run_sync(tmp_path, home, script)

    assert result.returncode == 1, result.stdout + result.stderr
    assert [mirror.read_bytes() for mirror in mirrors] == before
