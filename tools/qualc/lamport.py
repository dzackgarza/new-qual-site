"""Structured proofs: the pandoc-config `lamport_proof.lua` filter, run in batch.

A solution's proof is written in the filter's syntax (`::: {.pf}`, `.pf-step`,
`.pf-proof`, `.pf-qed`, `[step](#label){.pf-ref}`). The filter owns the grammar,
the numbering and the rendering; this module only runs it over many documents in
a few `pandoc lua` processes.
"""

from __future__ import annotations

import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from .pandoc_batch import PARALLEL_MAP_MINIMUM, pandoc_executable, parallel_workers

LAMPORT_FILTER = Path.home() / ".pandoc" / "filters" / "lamport_proof.lua"
_BATCH = Path(__file__).with_name("lamport_batch.lua")

# The filter's classes (lamport_proof.lua, "Surface syntax"). They are proof
# structure the filter interprets, not section kinds.
LAMPORT_CLASSES = {
    "pf",
    "pf-step",
    "pf-qed",
    "pf-proof",
    "pf-ref",
    "pf-assume",
    "pf-prove",
    "pf-case",
    "pf-suffices",
    "pf-define",
    "pf-let",
    "pf-conj",
    "pf-disj",
}


@dataclass(frozen=True)
class LamportError:
    message: str


def _has_proof(document: str) -> bool:
    return '"pf"' in document


def _apply_batch(documents: list[str], output: str) -> list[str | LamportError]:
    """The filter over these documents, in one `pandoc lua` process."""
    completed = subprocess.run(
        [str(pandoc_executable()), "lua", str(_BATCH), str(LAMPORT_FILTER), output],
        input=json.dumps(documents),
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(f"pandoc lua {_BATCH.name} failed (exit {completed.returncode}): {completed.stderr.strip()[:500]}")
    return [entry["ok"] if "ok" in entry else LamportError(entry["error"]) for entry in json.loads(completed.stdout)]


def apply_lamport(documents: list[str], output: str) -> list[str | LamportError]:
    """Each Pandoc JSON document with the filter applied for `output`, or its error.

    Documents holding no `.pf` root pass through unchanged and cost nothing.
    """
    indices = [index for index, document in enumerate(documents) if _has_proof(document)]
    results: list[str | LamportError] = list(documents)
    if not indices:
        return results
    workers = parallel_workers() if len(indices) >= PARALLEL_MAP_MINIMUM else 1
    partitions = [indices[offset::workers] for offset in range(workers)]
    with ThreadPoolExecutor(max_workers=workers) as executor:
        filtered = executor.map(
            lambda partition: _apply_batch([documents[index] for index in partition], output),
            partitions,
        )
        for partition, batch in zip(partitions, filtered, strict=True):
            for index, result in zip(partition, batch, strict=True):
                results[index] = result
    return results
