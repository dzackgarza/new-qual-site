"""The bibliography mirror requires both authored source trees."""

from __future__ import annotations

from pathlib import Path

import pytest
import sync_bibliography


@pytest.mark.parametrize("missing", ["corpus", "wiki"])
def test_citation_scan_rejects_missing_source_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, missing: str
) -> None:
    (tmp_path / ("wiki" if missing == "corpus" else "corpus")).mkdir()
    monkeypatch.setattr(sync_bibliography, "ROOT", tmp_path)

    with pytest.raises(FileNotFoundError, match=missing):
        sync_bibliography.cited_keys()


def test_generated_bibliography_has_no_comment_header(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "vocabularies").mkdir()
    monkeypatch.setattr(sync_bibliography, "ROOT", tmp_path)
    monkeypatch.setattr(sync_bibliography, "cited_keys", lambda: ["Example"])
    monkeypatch.setattr(sync_bibliography, "export", lambda keys: "references:\n- id: Example\n  title: Example\n")
    assert sync_bibliography.main() == 0
    assert (tmp_path / "vocabularies" / "references.yaml").read_text() == "references:\n- id: Example\n  title: Example\n"
