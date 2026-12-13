"""The record each run leaves behind, read back the way a timing question is.

Issue #145: a run of the suite and a run of `qualc check` each write a file
named by commit and start time, in a directory no later run overwrites and
outside git, and a timing question is answered from that file instead of from
a second run of the work.

Nothing here times anything. `qualc check` writes the wall time of each of its
checks as they run; native pytest reporting plugins write the JUnit and
phase-level JSON artifacts. These tests read those files back, which is the
reading a person does when they ask where a run's time went.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from xml.etree import ElementTree

import pytest
from conftest import ROOT, fixture_repo, run_qualc
from qualc import runrecord

PROBE = ROOT / "tests" / "fixtures" / "run_record_probe.py"
NAME = re.compile(r"^[0-9a-f]{12}-\d{8}T\d{6}\.\d{3}Z-(qualc-check|qualc-build|pytest)\.json$")


def git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)
    return done.stdout.strip()


def committed(root: Path) -> str:
    """The fixture repo as a commit, since a record is named by one."""
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "-c", "core.hooksPath=/dev/null", "-c", "user.email=record@example.invalid", "-c", "user.name=record", "commit", "-qm", "fixture")
    return git(root, "rev-parse", "HEAD")


def test_qualc_check_writes_its_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    work = fixture_repo(tmp_path)
    commit = committed(work)
    store = tmp_path / "records"
    monkeypatch.setenv(runrecord.DIRECTORY_ENV, str(store))

    result = run_qualc("check", work)
    assert result.returncode == 0, result.stderr
    assert f"record: {store}" in result.stdout

    found = runrecord.records(runrecord.QUALC_CHECK)
    assert len(found) == 1, [path for path, _ in found]
    path, record = found[0]
    assert NAME.match(path.name), path.name
    assert path.name.startswith(commit[:12])
    assert record["commit"] == commit
    assert record["command"] == "check"
    assert record["exit_status"] == 0
    assert not path.is_relative_to(work), "the record belongs outside the checkout"

    checks = {entry["check"]: entry for entry in record["checks"]}
    assert {"parse-cards", "validate-index", "parse-wiki-pages", "lamport-proofs"} <= set(checks)
    assert checks["parse-cards"]["seconds"] > 0
    assert all(entry["seconds"] >= 0 for entry in checks.values()), checks
    assert all(entry["errors"] == 0 for entry in checks.values()), checks
    assert sum(entry["seconds"] for entry in checks.values()) <= record["wall_seconds"] + 0.001
    assert record["cards"] > 0 and record["wiki_pages"] > 0


@pytest.mark.parametrize(("workers", "explicit", "fail"), [(0, False, False), (2, False, False), (2, True, False), (0, True, True)])
def test_pytest_run_writes_its_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, workers: int, explicit: bool, fail: bool,
) -> None:
    store = tmp_path / "records"
    monkeypatch.setenv(runrecord.DIRECTORY_ENV, str(store))
    environment = {**os.environ, runrecord.DIRECTORY_ENV: str(store), "PYTEST_ADDOPTS": ""}
    environment["QUALC_RECORD_PROBE_FAIL"] = "1" if fail else "0"
    args = [sys.executable, "-m", "pytest", str(PROBE), "-q", "-o", "addopts=", "-p", "no:cacheprovider"]
    if workers:
        args.extend(["-n", str(workers)])
    if explicit:
        args.extend(["--junitxml", str(tmp_path / "chosen.xml"), "--json-report",
                     "--json-report-file", str(tmp_path / "chosen.json")])
    result = subprocess.run(
        args,
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == int(fail), result.stdout + result.stderr

    found = runrecord.records(runrecord.PYTEST)
    assert len(found) == 1, [path for path, _ in found]
    path, record = found[0]
    assert NAME.match(path.name), path.name
    assert record["commit"] == git(ROOT, "rev-parse", "HEAD")
    assert record["exit_status"] == int(fail)
    assert record["collected"] == 2
    assert record["argv"] == args[3:]
    assert runrecord.records() == found

    assert "tests" not in record, "the run envelope must not duplicate a test report"
    native = store / record["artifacts"]["pytest_json"]
    if explicit:
        assert native.read_bytes() == (tmp_path / "chosen.json").read_bytes()
        assert native != tmp_path / "chosen.json"
    report = json.loads(native.read_text())
    reported = {entry["nodeid"]: entry for entry in report["tests"]}
    assert set(reported) == {f"{PROBE.relative_to(ROOT)}::{name}" for name in ("test_recorded_slowly", "test_recorded_quickly")}
    slow = reported[f"{PROBE.relative_to(ROOT)}::test_recorded_slowly"]
    assert set(slow) >= {"setup", "call", "teardown"}
    assert slow["call"]["duration"] >= 0.02
    assert slow["call"]["outcome"] == "passed"
    assert any("call" in line and "test_recorded_slowly" in line for line in runrecord.summary(record))
    assert report["exitcode"] == int(fail)
    assert reported[f"{PROBE.relative_to(ROOT)}::test_recorded_quickly"]["call"]["outcome"] == ("failed" if fail else "passed")
    junit = store / record["artifacts"]["junit_xml"]
    if explicit:
        assert junit.read_bytes() == (tmp_path / "chosen.xml").read_bytes()
        assert junit != tmp_path / "chosen.xml"
    assert junit.is_file()
    body = junit.read_text()
    assert 'name="test_recorded_slowly" time="' in body
    measured = re.search(r'name="test_recorded_slowly" time="([0-9.]+)"', body)
    assert measured is not None
    assert float(measured.group(1)) > 0



@pytest.mark.parametrize("workers", [0, 2])
def test_pytest_phase_history_including_failed_setup(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, workers: int,
) -> None:
    probe = PROBE.with_name("run_record_phase_probe.py")
    store = tmp_path / "records"
    chosen_xml, chosen_json = tmp_path / "report.xml", tmp_path / "report.json"
    monkeypatch.setenv(runrecord.DIRECTORY_ENV, str(store))
    environment = {**os.environ, "PYTEST_ADDOPTS": ""}
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(probe), "-q", "-o", "addopts=", "-p", "no:cacheprovider",
         "-n", str(workers), "--junitxml", str(chosen_xml), "--json-report",
         "--json-report-file", str(chosen_json)],
        cwd=ROOT, env=environment, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    found = runrecord.records(runrecord.PYTEST)
    assert len(found) == 1, found
    _, record = found[0]
    assert record["exit_status"] == 1
    assert record["collected"] == 2
    assert "tests" not in record
    for key, chosen in (("junit_xml", chosen_xml), ("pytest_json", chosen_json)):
        snapshot = store / record["artifacts"][key]
        assert snapshot != chosen
        assert snapshot.read_bytes() == chosen.read_bytes()

    junit = ElementTree.parse(chosen_xml)
    assert len(junit.findall(".//error")) == 1
    assert not junit.findall(".//failure")
    report = json.loads(chosen_json.read_text())
    assert report["exitcode"] == 1
    assert report["summary"]["passed"] == report["summary"]["error"] == 1
    cases = {case["nodeid"]: case for case in report["tests"]}
    prefix = f"{probe.relative_to(ROOT)}::"
    assert set(cases) == {prefix + "test_complete_phases", prefix + "test_failed_setup"}
    complete = cases[prefix + "test_complete_phases"]
    failed = cases[prefix + "test_failed_setup"]
    assert all(complete[phase]["outcome"] == "passed" for phase in ("setup", "call", "teardown"))
    assert complete["setup"]["duration"] >= 0.025
    assert complete["call"]["duration"] >= 0.08
    assert complete["teardown"]["duration"] >= 0.16
    assert len({f"{complete[phase]['duration']:.3f}" for phase in ("setup", "call", "teardown")}) == 3
    assert failed["setup"]["outcome"] == "failed"
    assert failed["teardown"]["outcome"] == "passed"
    assert "call" not in failed

    history = subprocess.run(
        [sys.executable, "-m", "qualc.runrecord", "--tool", "pytest", "--latest"],
        cwd=ROOT, env=environment, capture_output=True, text=True, check=False,
    )
    assert history.returncode == 0, history.stdout + history.stderr
    assert not history.stderr, history.stderr
    expected = sorted(
        (f"{case[phase]['duration']:.3f}", phase, nodeid)
        for nodeid, case in cases.items()
        for phase in ("setup", "call", "teardown") if phase in case
    )
    shown = sorted(re.findall(r"^\s+(\d+\.\d{3})s\s+(setup|call|teardown)\s+([^\n]+)$", history.stdout, re.MULTILINE))
    assert len(expected) == 5
    assert shown == expected, history.stdout


def test_timing_history_survives_reused_paths_and_relocation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    store = tmp_path / "records"
    chosen_xml, chosen_json = tmp_path / "report.xml", tmp_path / "report.json"
    monkeypatch.setenv(runrecord.DIRECTORY_ENV, str(store))
    environment = {**os.environ, "PYTEST_ADDOPTS": ""}
    args = [
        sys.executable, "-m", "pytest", str(PROBE), "-q", "-o", "addopts=", "-p", "no:cacheprovider",
        "--junitxml", str(chosen_xml), "--json-report", "--json-report-file", str(chosen_json),
    ]
    earlier = None
    snapshots: dict[str, bytes] = {}
    expected_slow_times: list[str] = []
    for fail in (False, True):
        result = subprocess.run(
            args, cwd=ROOT, env={**environment, "QUALC_RECORD_PROBE_FAIL": "1" if fail else "0"},
            capture_output=True, text=True, check=False,
        )
        assert result.returncode == int(fail), result.stdout + result.stderr
        found = runrecord.records()
        assert len(found) == (2 if fail else 1), found
        path, record = found[0]
        assert record["exit_status"] == int(fail)
        assert record["argv"] == args[3:]
        assert "tests" not in record, "the run envelope must not duplicate a test report"
        for key, chosen in (("junit_xml", chosen_xml), ("pytest_json", chosen_json)):
            name = record["artifacts"][key]
            assert Path(name).parent == Path(".")
            assert (store / name).read_bytes() == chosen.read_bytes()
            if not fail:
                snapshots[name] = chosen.read_bytes()
        report = json.loads(chosen_json.read_text())
        slow = next(case for case in report["tests"] if case["nodeid"].endswith("::test_recorded_slowly"))
        expected_slow_times.append(f"{slow['call']['duration']:.3f}")
        if not fail:
            earlier = path
        else:
            assert found[1][0] == earlier
            assert all((store / name).read_bytes() == value for name, value in snapshots.items())
            assert chosen_json.read_bytes() not in snapshots.values()
            assert chosen_xml.read_bytes() not in snapshots.values()

    legacy = runrecord.Run(
        tool=runrecord.PYTEST, commit=git(ROOT, "rev-parse", "HEAD"),
        started=datetime(2020, 1, 1, tzinfo=UTC), directory=store,
    )
    legacy.write(exit_status=0, entries={
        "collected": 1, "tests": [
            {"nodeid": "legacy::test_example", "phase": "call", "seconds": 0.125, "outcome": "passed"},
        ],
    })

    def history(directory: Path) -> str:
        result = subprocess.run(
            [sys.executable, "-m", "qualc.runrecord"], cwd=ROOT,
            env={**environment, runrecord.DIRECTORY_ENV: str(directory)},
            capture_output=True, text=True, check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        assert not result.stderr, result.stderr
        assert result.stdout.startswith(f"3 record(s) in {directory.resolve()}\n")
        shown_slow_times = re.findall(r"(\d+\.\d{3})s\s+call\s+[^\n]*::test_recorded_slowly", result.stdout)
        assert sorted(shown_slow_times) == sorted(expected_slow_times)
        assert re.search(r"0\.125s\s+call\s+legacy::test_example", result.stdout)
        return result.stdout.split("\n", 1)[1]

    original_history = history(store)
    relocated = tmp_path / "downloaded-records"
    shutil.copytree(store, relocated)
    shutil.rmtree(store)
    assert history(relocated) == original_history


def test_the_default_store_is_outside_the_checkout(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(runrecord.DIRECTORY_ENV, raising=False)
    store = runrecord.records_dir()
    assert not store.is_relative_to(ROOT), store
    assert not store.is_relative_to(ROOT / "build")
    assert subprocess.run(["git", "-C", str(store), "rev-parse", "--show-toplevel"], capture_output=True, check=False).returncode != 0


def test_a_checkout_with_no_commit_to_name_a_run_writes_none(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert runrecord.new_run(runrecord.QUALC_CHECK, tmp_path) is None
    assert capsys.readouterr().err == ""

    (tmp_path / ".git").mkdir()
    assert runrecord.new_run(runrecord.QUALC_CHECK, tmp_path) is None
    assert "writes no record" in capsys.readouterr().err
