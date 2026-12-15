"""Exact Git tree and blob transport shared by revision-specific consumers."""

from __future__ import annotations

import io
import subprocess
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class TreeEntry:
    path: Path
    kind: bytes
    oid: bytes


def tree_entries(root: Path, revision: str, paths: Sequence[str | Path]) -> list[TreeEntry]:
    """List the selected entries of a tree, without consulting the working tree."""
    listing = subprocess.run(
        ["git", "ls-tree", "-r", "-z", revision, "--", *paths],
        cwd=root, check=True, stdout=subprocess.PIPE,
    ).stdout
    entries = []
    for record in listing.split(b"\0"):
        if record:
            metadata, name = record.split(b"\t", 1)
            _mode, kind, oid = metadata.split()
            entries.append(TreeEntry(Path(name.decode("utf-8")), kind, oid))
    return entries


def batch_blobs(root: Path, entries: Sequence[TreeEntry]) -> Iterator[tuple[Path, bytes]]:
    """Yield raw blobs in request order; repeated object IDs retain their paths."""
    if not entries:
        return
    snapshot = subprocess.run(
        ["git", "cat-file", "--batch"],
        input=b"".join(entry.oid + b"\n" for entry in entries),
        cwd=root, check=True, stdout=subprocess.PIPE,
    ).stdout
    blobs = io.BytesIO(snapshot)
    for entry in entries:
        header = blobs.readline().split()
        if len(header) != 3 or header[:2] != [entry.oid, b"blob"]:
            raise ValueError(f"Unexpected Git blob response for {entry.path}: {header!r}")
        size = int(header[2])
        data = blobs.read(size)
        if len(data) != size or blobs.read(1) != b"\n":
            raise ValueError(f"Incomplete Git blob response for {entry.path}")
        yield entry.path, data
    if blobs.read(1):
        raise ValueError("Unexpected trailing Git blob response")


def read_blob(root: Path, revision: str | None, path: Path, *, stderr: int | None = None) -> subprocess.CompletedProcess[bytes]:
    """Read exact tree or selected-index object bytes without newline translation."""
    spec = f"{'' if revision is None else revision}:{path.as_posix()}"
    return subprocess.run(
        ["git", "show", spec], cwd=root, stdout=subprocess.PIPE,
        stderr=stderr,
    )


def _normalized_text(data: bytes) -> str:
    with io.TextIOWrapper(io.BytesIO(data), encoding="utf-8") as stream:
        return stream.read()


def read_text(root: Path, revision: str | None, path: Path, *, stderr: int | None = None) -> subprocess.CompletedProcess[str]:
    """Project the raw object into the existing callers' universal-newline text."""
    result = read_blob(root, revision, path, stderr=stderr)
    return subprocess.CompletedProcess(
        result.args, result.returncode, _normalized_text(result.stdout),
        _normalized_text(result.stderr) if result.stderr is not None else None,
    )
