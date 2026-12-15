"""The shared input boundary reads native Git objects, not checkout or archive bytes."""

import os
import subprocess
import sys
from contextlib import chdir
from pathlib import Path

import pytest

from qualc.authoring import previous_source, tree_blobs, tree_sources, version_source
from qualc.git_objects import batch_blobs, read_text, tree_entries


def git(root: Path, *args: str | Path, env: dict[str, str] | None = None) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, input=b"", env=env,
    ).stdout


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    git(tmp_path, "init", "-q")
    git(tmp_path, "config", "user.name", "Git transport test")
    git(tmp_path, "config", "user.email", "transport@example.invalid")
    git(tmp_path, "config", "commit.gpgsign", "false")
    return tmp_path


def test_tree_and_batch_read_exact_objects(repo: Path) -> None:
    repeated = "line one\nαβ and $Format:%H$\n".encode()
    authored = {
        Path("corpus/one space café.md"): repeated,
        Path("corpus/another.md"): repeated,
        Path("corpus/empty.md"): b"",
        Path("corpus/.md"): b"dotfile",
        Path("corpus/no final newline.md"): "γ\nδ".encode(),
        Path("corpus/with final newline.md"): "γ\nδ\n".encode(),
        Path("corpus/CRLF.md"): b"one\r\ntwo\r\n",
        Path("wiki/tab\tname.md"): "é\n".encode(),
        Path("publications/guide.yaml"): b"sections: []\n",
    }
    outside = {
        Path("corpus/ignored.txt"): b"not selected",
        Path("README.md"): b"outside scope",
        Path(".gitattributes"): b"*.md -text export-subst\ncorpus/empty.md export-ignore\n",
    }
    for path, content in (authored | outside).items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_bytes(content)
    git(repo, "add", ".")
    git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-qm", "native bytes")
    git(repo, "tag", "candidate")
    changed = Path("corpus/one space café.md")
    (repo / changed).write_bytes(b"staged")
    git(repo, "add", changed)
    (repo / changed).write_bytes(b"unstaged")

    entries = tree_entries(repo, "candidate", ("corpus/", "wiki/", "publications/"))
    selected = [entry for entry in entries if entry.kind == b"blob" and entry.path.name.endswith((".md", ".yaml"))]
    native = {path: git(repo, "cat-file", "blob", f"candidate:{path.as_posix()}") for path in authored}
    assert dict(batch_blobs(repo, selected)) == native == authored
    assert len(selected) == len(authored)
    by_path = {entry.path: entry.oid for entry in selected}
    assert by_path[changed] == by_path[Path("corpus/another.md")]
    with chdir(repo):
        assert tree_sources("candidate") == {path: data.decode("utf-8") for path, data in native.items()}
        assert tree_blobs("candidate", ["corpus/"]) == {
            entry.path.as_posix(): entry.oid.decode("ascii")
            for entry in entries if entry.path.parts[0] == "corpus"
        }
        assert read_text(repo, "candidate", changed).stdout == repeated.decode()
        assert version_source(changed, "index") == "staged"
        assert previous_source(changed, "candidate") == repeated.decode()
        assert native[Path("corpus/CRLF.md")] == b"one\r\ntwo\r\n"
        assert read_text(repo, "candidate", Path("corpus/CRLF.md")).stdout == "one\ntwo\n"

        empty = git(repo, "mktree").decode().strip()
        assert tree_entries(repo, empty, ("corpus",)) == []
        assert list(batch_blobs(repo, [])) == []
        assert tree_sources(empty) == {}
        assert previous_source(changed, empty) == ""
        with pytest.raises(subprocess.CalledProcessError):
            previous_source(changed, "not-a-revision")


def test_single_read_uses_git_selected_temporary_index(repo: Path) -> None:
    path = Path("card.md")
    (repo / path).write_bytes(b"committed")
    git(repo, "add", path)
    git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-qm", "baseline")
    (repo / path).write_bytes(b"ordinary index")
    git(repo, "add", path)
    alternate = {**os.environ, "GIT_INDEX_FILE": str(repo / "other-index")}
    git(repo, "read-tree", "HEAD", env=alternate)
    (repo / path).write_bytes(b"temporary index")
    git(repo, "add", path, env=alternate)
    (repo / path).write_bytes(b"working tree")
    result = subprocess.run(
        [sys.executable, "-c", "from pathlib import Path; from qualc.authoring import version_source; from qualc.git_objects import read_text; p=Path('card.md'); assert read_text(Path.cwd(), None, p).stdout == 'temporary index'; assert version_source(p, 'index') == 'temporary index'; assert version_source(p, 'HEAD') == 'committed'"],
        cwd=repo, env=alternate, check=True, capture_output=True,
    )
    assert result.returncode == 0
    with chdir(repo):
        assert version_source(path, "index") == "ordinary index"


def test_single_blob_preserves_committed_and_staged_raw_bytes(repo: Path) -> None:
    from qualc.git_objects import read_blob

    path = Path("card.md")
    committed = b"first\r\nsecond\r\n"
    staged = b"staged\r\nthird\r"
    (repo / ".gitattributes").write_text("*.md -text\n")
    (repo / path).write_bytes(committed)
    git(repo, "add", ".")
    git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-qm", "CRLF blob")
    (repo / path).write_bytes(staged)
    git(repo, "add", path)
    (repo / path).write_bytes(b"dirty")
    assert read_blob(repo, "HEAD", path).stdout == git(repo, "cat-file", "blob", "HEAD:card.md") == committed
    assert read_blob(repo, None, path).stdout == git(repo, "cat-file", "blob", ":card.md") == staged
    assert dict(batch_blobs(repo, tree_entries(repo, "HEAD", [path])))[path] == committed
    with chdir(repo):
        assert version_source(path, "HEAD") == "first\nsecond\n"
        assert version_source(path, "index") == "staged\nthird\n"
