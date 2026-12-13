"""Real pytest stages, collected only by the run-record regression."""

from __future__ import annotations

import time
from collections.abc import Iterator

import pytest


@pytest.fixture
def measured_phases() -> Iterator[None]:
    time.sleep(0.025)
    yield
    time.sleep(0.16)


@pytest.fixture
def failed_setup() -> None:
    time.sleep(0.04)
    pytest.fail("setup failed before the test body")


def test_complete_phases(measured_phases: None) -> None:
    time.sleep(0.08)


def test_failed_setup(failed_setup: None) -> None:
    pytest.fail("the test body must not execute after a failed setup")
