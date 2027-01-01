"""What CI's `corpus-reports` artifact carries.

The `reports` job uploads an explicit path list, so a report not named in it is not in the
artifact however often it is written. This reads the list from the workflow file.
"""

from __future__ import annotations

from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parent.parent / ".github/workflows/corpus-reports.yml"


def test_the_report_artifact_names_each_generated_report() -> None:
    document = yaml.safe_load(WORKFLOW.read_text())
    uploads = [
        step
        for step in document["jobs"]["reports"]["steps"]
        if str(step.get("uses", "")).startswith("actions/upload-artifact")
    ]
    assert len(uploads) == 1, f"the reports job uploads {len(uploads)} artifacts; this test reads one"
    assert uploads[0]["with"]["path"].split() == [
        "BACKLOG.md",
        "queues/C-unsolved-cards.md",
        "queues/D-prose-only-solutions.md",
        "corpus-reports-revision.txt",
    ]
