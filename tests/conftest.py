"""Shared test scaffolding.

Most tests that inject one card to prove one rule were copying the **real**
corpus to do it -- ~7,200 cards re-parsed through pandoc per test, several times
per suite run, on every commit and every push. The claim under test in those
cases is about the injected card, not about the corpus, so a small fixture
corpus proves it identically and in about a second.

`tests/fixtures/kinds` already exists for exactly this and `test_kind_fixtures`
already uses it; this just makes the pattern shared.

The real corpus is still the right input for
`test_corpus_layout_is_semantically_inert` (the architectural claim is about this
corpus's layout). That test is most of the suite's runtime; sharing its build is
the next real saving and needs its own change.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from qualc import runrecord
from qualc.diagnostics import DiagnosticCode

ROOT = Path(__file__).resolve().parent.parent
FIXTURE_CORPUS = Path(__file__).resolve().parent / "fixtures" / "kinds"


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config: pytest.Config) -> None:
    """Keep this run's own duration report, where the next run cannot overwrite it.

    The work is in `qualc.runrecord`: the record directory, the file named by
    commit and start time, and native JUnit and JSON artifacts (issue #145).
    """
    runrecord.pytest_configure(config)


@pytest.hookimpl(optionalhook=True)
def pytest_configure_node(node: Any) -> None:
    runrecord.pytest_configure_node(node)


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Last, so the native reporting plugins have written their artifacts."""
    runrecord.pytest_sessionfinish(session, exitstatus)


SUBJECTS = (("Algebra", "Algebra"), ("Topology", "Topology"), ("Complex_Analysis", "Complex Analysis"), ("Real_Analysis", "Real Analysis"))


def write_subject_branches(work: Path) -> None:
    """The wiki branches this suite's cards are classified under.

    A subject is a wiki folder -- that is where the area list is read from --
    so a corpus that classifies a card as algebra is a corpus with an Algebra
    branch. Without them every fixture card sits in an unknown area.
    """
    for subject, title in SUBJECTS:
        branch = work / "wiki" / subject
        branch.mkdir(parents=True, exist_ok=True)
        (branch / "index.md").write_text(f"---\ntitle: {title}\norder: 1\n---\n\n# {title}\n")


def fixture_repo(tmp_path: Path, cards: dict[str, str] | None = None) -> Path:
    """A minimal valid repo: the kind fixtures plus whatever `cards` adds.

    No manifests -- the real ones name cards from the real corpus, and a
    publication is a separate decision from what a card must support.
    """
    work = tmp_path / "repo"
    for sub in ("vocabularies", "site"):
        shutil.copytree(ROOT / sub, work / sub)
    table_script = ROOT / "assets" / "scripts" / "catalog-tables.js"
    (work / "assets" / "scripts").mkdir(parents=True)
    shutil.copy(table_script, work / "assets" / "scripts" / table_script.name)
    shutil.copytree(FIXTURE_CORPUS, work / "corpus")
    (work / "publications").mkdir()
    write_subject_branches(work)
    for name, text in (cards or {}).items():
        (work / "corpus" / name).write_text(text)
    return work


@pytest.fixture(scope="session")
def built_fixture(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The unmodified fixture repo, built once for every test that only reads the output.

    A test that changes the corpus or wiki before building needs its own repo;
    one that only inspects what the fixtures render shares this build. Reading
    it must not write into it.
    """
    work = fixture_repo(tmp_path_factory.mktemp("built"))
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    return work


def run_qualc(command: str, root: Path) -> subprocess.CompletedProcess[str]:
    """The CLI as a reader runs it: diagnostics on stderr in human wording."""
    return _run_qualc(command, root)


def run_qualc_json(command: str, root: Path) -> subprocess.CompletedProcess[str]:
    """The CLI with `--json`, so a test can assert on the diagnostic code."""
    return _run_qualc(command, root, "--json")


def _run_qualc(command: str, root: Path, *flags: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, "-m", "qualc", command, "--root", str(root), *flags], capture_output=True, text=True, check=False)


def diagnostic_codes(root: Path) -> list[DiagnosticCode]:
    """The codes `qualc check` reports, through the real CLI boundary.

    Tests assert on the `DiagnosticCode` members rather than on stderr wording:
    the member is the diagnostic's identity, the message is presentation.
    Substring matching on the message passes when it is reworded and passes
    when an unrelated diagnostic happens to share a word.
    """
    result = run_qualc_json("check", root)
    if result.returncode == 0:
        return []
    return [DiagnosticCode(entry["code"]) for entry in json.loads(result.stderr)]
