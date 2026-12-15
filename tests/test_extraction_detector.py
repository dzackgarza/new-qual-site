from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "tools" / "extraction_detector.py"


def card(body: str, card_id: str = "P-TEST") -> str:
    return f"""---
id: {card_id}
kind: problem
---

::: {{.problem}}
{body}
:::
"""


def run_detector(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *args],
        text=True,
        capture_output=True,
        check=False,
    )


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=repo, text=True, capture_output=True, check=True)


def write_card(root: Path, body: str, card_id: str = "P-TEST") -> Path:
    path = root / "corpus" / "collections" / "SRC-TEST" / f"{card_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(card(body, card_id))
    return path


def init_repo(tmp_path: Path, body: str) -> tuple[Path, Path]:
    repo = tmp_path / "repo"
    path = write_card(repo, body)
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Test")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "add", ".")
    git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-q", "-m", "base")
    return repo, path


def test_report_ignores_unicode_math_inside_dollar_spans(tmp_path: Path) -> None:
    write_card(tmp_path, r"Let $H\cap K$ be a subgroup and $A\subseteq B$.")
    result = run_detector(tmp_path)
    assert result.returncode == 0
    assert "Extraction detector: 0 problem card(s)" in result.stdout


def test_report_rejects_a_missing_corpus(tmp_path: Path) -> None:
    result = run_detector(tmp_path)
    assert result.returncode != 0
    assert "collections" in result.stderr


def test_report_rejects_unreadable_card_bytes(tmp_path: Path) -> None:
    path = write_card(tmp_path, "A problem.")
    path.write_bytes(b"\xff")
    result = run_detector(tmp_path)
    assert result.returncode != 0
    assert "UnicodeDecodeError" in result.stderr


def test_report_lists_unicode_math_outside_dollar_spans(tmp_path: Path) -> None:
    write_card(tmp_path, "Let H∩K be a subgroup of G.")
    result = run_detector(tmp_path)
    assert result.returncode == 0
    assert "Extraction detector: 1 problem card(s)" in result.stdout
    assert "P-TEST: ∩ (1)" in result.stdout


def test_report_recognizes_exercise_and_compact_problem_fences(tmp_path: Path) -> None:
    exercise = write_card(tmp_path, "Let x∈A.", "P-EXERCISE")
    exercise.write_text(card("Let x∈A.", "P-EXERCISE").replace("::: {.problem}", "::: exercise"))
    compact = write_card(tmp_path, "Let y∉B.", "P-COMPACT")
    compact.write_text(card("Let y∉B.", "P-COMPACT").replace("::: {.problem}", ":::{.problem}"))

    result = run_detector(tmp_path)

    assert result.returncode == 0
    assert "Extraction detector: 2 problem card(s)" in result.stdout
    assert "P-EXERCISE: ∈ (1)" in result.stdout
    assert "P-COMPACT: ∉ (1)" in result.stdout


def test_report_lists_mineru_spaced_latex_inside_dollar_spans(tmp_path: Path) -> None:
    write_card(tmp_path, r"Show $x ^ { 6 } + 5 3 9 x$ and $\operatorname* { l i m } _ { t \to \infty } x$.")
    result = run_detector(tmp_path)
    assert result.returncode == 0
    assert "Extraction detector: 1 problem card(s)" in result.stdout
    assert "P-TEST: mineru-spaced (3)" in result.stdout


def test_report_ignores_authored_latex(tmp_path: Path) -> None:
    write_card(tmp_path, r"Show $x^{6} + 539x$ and $\lim_{t \to \infty} \frac{1}{t} = 0$.")
    result = run_detector(tmp_path)
    assert result.returncode == 0
    assert "Extraction detector: 0 problem card(s)" in result.stdout


def test_report_ignores_non_math_unicode_prose(tmp_path: Path) -> None:
    write_card(tmp_path, "Prove the author’s claim about Café spaces.")
    result = run_detector(tmp_path)
    assert result.returncode == 0
    assert "Extraction detector: 0 problem card(s)" in result.stdout


def test_push_gate_rejects_a_finding_introduced_since_the_pushed_base(tmp_path: Path) -> None:
    repo, path = init_repo(tmp_path, r"Let $x\in A$.")
    base = git(repo, "rev-parse", "HEAD").stdout.strip()
    path.write_text(card("Let x∈A."))
    git(repo, "commit", "-q", "--no-verify", "-am", "content")

    result = run_detector(repo, "--range-gate", base)

    assert result.returncode == 1
    assert "extraction findings 0 -> 1" in result.stderr


def test_push_gate_rejects_mineru_spaced_latex_introduced_since_the_pushed_base(tmp_path: Path) -> None:
    repo, path = init_repo(tmp_path, r"Let $x^{6}$.")
    base = git(repo, "rev-parse", "HEAD").stdout.strip()
    path.write_text(card(r"Let $x ^ { 6 }$."))
    git(repo, "commit", "-q", "--no-verify", "-am", "content")

    result = run_detector(repo, "--range-gate", base)

    assert result.returncode == 1
    assert "extraction findings 0 -> 1" in result.stderr


def test_push_gate_allows_a_range_that_repairs_a_legacy_finding(tmp_path: Path) -> None:
    repo, path = init_repo(tmp_path, "Let x∈A and A⊆B.")
    base = git(repo, "rev-parse", "HEAD").stdout.strip()
    path.write_text(card(r"Let x∈A and $A\subseteq B$."))
    git(repo, "commit", "-q", "--no-verify", "-am", "content")

    assert run_detector(repo, "--range-gate", base).returncode == 0


def test_push_gate_checks_literal_unicode_path(tmp_path: Path) -> None:
    repo, path = init_repo(tmp_path, r"Let $x\in A$.")
    base = git(repo, "rev-parse", "HEAD").stdout.strip()
    git(repo, "config", "core.quotePath", "true")
    renamed = path.with_name("café.md")
    path.rename(renamed)
    renamed.write_text(card("Let x∈A."))
    git(repo, "add", ".")
    git(repo, "commit", "-q", "--no-verify", "-m", "Unicode path regression")

    result = run_detector(repo, "--range-gate", base)

    assert result.returncode == 1, result.stdout + result.stderr
    assert "café.md: extraction findings 0 -> 1" in result.stderr

    from extraction_detector import _changed_paths

    native = subprocess.run(
        ["git", "diff", "--name-only", "-z", "--diff-filter=ACMR", base, "HEAD", "--", "corpus/collections"],
        cwd=repo, capture_output=True, check=True,
    ).stdout
    assert native == renamed.relative_to(repo).as_posix().encode("utf-8") + b"\0"
    assert _changed_paths(repo, base) == [renamed.relative_to(repo)]
    renamed.write_text(card(r"Let $x\in A$."))
    git(repo, "commit", "-q", "--no-verify", "-am", "repair")
    assert run_detector(repo, "--range-gate", base).returncode == 0
