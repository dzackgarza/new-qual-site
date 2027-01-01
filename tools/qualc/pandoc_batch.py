"""One build-scoped Pandoc process with independent batched conversions.

Fan-out of the corpus-wide pools comes from :func:`parallel_workers`: bounded to
``PARALLEL_WORKERS_FLOOR``..``PARALLEL_WORKERS_CEILING``, reduced by the load the
machine already carries, and overridable for a gate run with the environment
variable ``QUALC_PARALLEL_WORKERS``.
"""

from __future__ import annotations

import base64
import fcntl
import hashlib
import http.client
import io
import json
import math
import os
import platform
import subprocess
import tarfile
import tempfile
import time
import urllib.request
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from types import TracebackType
from typing import Any, Self

import psutil

BATCH_SIZE = 256
#: Fan-out of the corpus-wide pools. Bounded above because each worker is a
#: separate OS process (or thread) driving its own work, and issue #100 records a
#: load average of 29 on 12 cores when eight were used on a loaded machine.
PARALLEL_WORKERS_CEILING = 8
PARALLEL_WORKERS_FLOOR = 1
#: Cores left for everything else on the machine, including the Pandoc servers.
PARALLEL_LOAD_RESERVE_CORES = 1.0
#: Explicit override, e.g. `QUALC_PARALLEL_WORKERS=2`. Documented here and in
#: `parallel_workers`; an unparsable or out-of-range value is an error rather
#: than a silent fallback, because a typo should not quietly change the fan-out.
PARALLEL_WORKERS_ENV = "QUALC_PARALLEL_WORKERS"
SERVER_START_ATTEMPTS = 500
SERVER_START_INTERVAL_SECONDS = 0.01
# `pandoc server --timeout` is a deadline on ONE REQUEST, not an idle timeout:
# a request that outlives it is answered with an empty 503 and the server stays
# up, ready for the next one. Verified against the pinned Pandoc 3.10.2 here —
# a server started with `--timeout 2` survived a 36 s idle gap, returned 503
# after exactly 2.0 s for a request that needed longer, and served the next
# request normally. A loaded machine can push a 256-document batch past 30 s
# (issue #100 records a load average of 29 on 12 cores), which is why the
# deadline is generous and the client's timeout is longer still: the client must
# outlast the server so that a too-slow batch arrives as the 503 `_request` can
# recover from, rather than as a bare socket timeout that says nothing.
SERVER_REQUEST_DEADLINE_SECONDS = 300
SERVER_REQUEST_TIMEOUT_SECONDS = SERVER_REQUEST_DEADLINE_SECONDS + 60
HTTP_SERVICE_UNAVAILABLE = 503


class PandocBatchError(RuntimeError):
    """The persistent Pandoc boundary failed or returned an invalid response."""


def _describe_transport_failure(error: BaseException, deadline_seconds: int) -> str:
    """Say what was seen, and only then what it might mean.

    An empty 503 is the server's own report that the request outlived its
    deadline — that is read off the protocol, and the pinned Pandoc 3.10.2 was
    observed doing exactly this. Every other transport error here is only
    *consistent* with an expired deadline: a truncated response, a reset
    connection or unparsable JSON can equally come from a server that died, ran
    out of memory or answered something malformed. None of them proves the
    deadline expired, so the message reports the observed failure first and
    marks the inference as such.
    """
    observed = f"{type(error).__name__}: {error}"
    if isinstance(error, urllib.error.HTTPError) and error.code == HTTP_SERVICE_UNAVAILABLE:
        return f"the server answered HTTP 503 {error.reason!r}, which is how it reports that a request outlived its {deadline_seconds}s deadline ({observed})"
    return (
        f"{observed}. This does not by itself establish why: a {deadline_seconds}s per-request deadline "
        "is one possible cause, and a server that exited, ran out of memory or answered malformed data "
        "would look the same to this client"
    )


def _one_minute_load() -> float | None:
    """The 1-minute load average, or None where the platform does not report one."""
    getloadavg = getattr(os, "getloadavg", None)
    if getloadavg is None:
        return None
    try:
        return float(getloadavg()[0])
    except OSError:  # pragma: no cover - platform-dependent
        return None


def parallel_workers(load: float | None = None, cpus: int | None = None) -> int:
    """How many pools may run at once: bounded, resource-aware, and overridable.

    The explicit override is the environment variable
    ``QUALC_PARALLEL_WORKERS``, an integer in ``PARALLEL_WORKERS_FLOOR``..
    ``PARALLEL_WORKERS_CEILING``. It wins over everything and is validated:
    a value that does not parse, or lies outside the bounds, raises
    ``PandocBatchError`` instead of being ignored.

    Without an override the count is what the machine can actually take: the CPU
    count, reduced by the work already runnable (the 1-minute load average,
    rounded up) and by ``PARALLEL_LOAD_RESERVE_CORES``, then clamped to the
    bounds. On an idle 12-core machine that is 8; on that machine at load 29 it
    is 1, which is the case issue #100 recorded. Where the platform reports no
    load average the count falls back to the CPU bound alone, and the result is
    never below ``PARALLEL_WORKERS_FLOOR`` nor above ``PARALLEL_WORKERS_CEILING``.
    """
    override = os.environ.get(PARALLEL_WORKERS_ENV, "").strip()
    if override:
        try:
            requested = int(override)
        except ValueError:
            raise PandocBatchError(
                f"{PARALLEL_WORKERS_ENV}={override!r} is not an integer; it must be "
                f"{PARALLEL_WORKERS_FLOOR}..{PARALLEL_WORKERS_CEILING}"
            ) from None
        if not PARALLEL_WORKERS_FLOOR <= requested <= PARALLEL_WORKERS_CEILING:
            raise PandocBatchError(
                f"{PARALLEL_WORKERS_ENV}={requested} is outside "
                f"{PARALLEL_WORKERS_FLOOR}..{PARALLEL_WORKERS_CEILING}"
            )
        return requested
    cores = cpus if cpus is not None else (os.cpu_count() or 1)
    cores = max(PARALLEL_WORKERS_FLOOR, cores)
    if load is None:
        load = _one_minute_load()
    if load is None:
        return max(PARALLEL_WORKERS_FLOOR, min(PARALLEL_WORKERS_CEILING, cores))
    spare = cores - math.ceil(load) - PARALLEL_LOAD_RESERVE_CORES
    return max(PARALLEL_WORKERS_FLOOR, min(PARALLEL_WORKERS_CEILING, int(spare)))


@dataclass(frozen=True)
class Citations:
    """What citeproc needs, as text. Both travel to the server in one request."""

    bibliography: str
    style: str


# The server accepts no `metadata` option, so `link-citations` travels as a
# metadata block ahead of the text; Pandoc merges it with any block the text
# carries. With it, citeproc makes every key of a citation its own link.
LINK_CITATIONS = "---\nlink-citations: true\n---\n\n"


@dataclass(frozen=True)
class PandocMessage:
    message: str
    verbosity: str


@dataclass(frozen=True)
class PandocOutput:
    output: str
    messages: tuple[PandocMessage, ...]


@dataclass(frozen=True)
class PandocFailure:
    error: str


PandocResult = PandocOutput | PandocFailure


def _read_markdown_partition(
    texts: list[str],
    markdown_format: str,
    citations: Citations | None,
) -> list[PandocResult]:
    with PandocServer() as pandoc:
        return pandoc.read_markdown(texts, markdown_format, citations)


def _write_markdown_partition(
    documents: list[str],
    markdown_format: str,
) -> list[PandocResult]:
    with PandocServer() as pandoc:
        return pandoc.write_markdown(documents, markdown_format)


def _write_html_partition(
    documents: list[str],
) -> list[PandocResult]:
    with PandocServer() as pandoc:
        return pandoc.write_html(documents)


def _parallel_results(
    partitions: list[list[str]],
    results: list[list[PandocResult]],
    workers: int,
) -> list[PandocResult]:
    ordered: list[PandocResult] = []
    for index in range(sum(map(len, partitions))):
        ordered.append(results[index % workers][index // workers])
    return ordered


def read_markdown_parallel(
    texts: list[str],
    markdown_format: str,
    citations: Citations | None = None,
) -> list[PandocResult]:
    if not texts:
        return []
    workers = min(parallel_workers(), len(texts))
    partitions = [texts[offset::workers] for offset in range(workers)]
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(
            executor.map(
                _read_markdown_partition,
                partitions,
                [markdown_format] * len(partitions),
                [citations] * len(partitions),
            )
        )
    return _parallel_results(partitions, results, workers)


def write_markdown_parallel(
    documents: list[str],
    markdown_format: str,
) -> list[PandocResult]:
    if not documents:
        return []
    workers = min(parallel_workers(), len(documents))
    partitions = [documents[offset::workers] for offset in range(workers)]
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(
            executor.map(
                _write_markdown_partition,
                partitions,
                [markdown_format] * len(partitions),
            )
        )
    return _parallel_results(partitions, results, workers)


def write_html_parallel(
    documents: list[str],
) -> list[PandocResult]:
    if not documents:
        return []
    workers = min(parallel_workers(), len(documents))
    partitions = [documents[offset::workers] for offset in range(workers)]
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(_write_html_partition, partitions))
    return _parallel_results(partitions, results, workers)


# Below this many items, starting worker processes costs more than it saves.
PARALLEL_MAP_MINIMUM = 1_000


def parallel_map[Item, Result](
    function: Callable[[Item], Result],
    items: list[Item],
    initializer: Callable[..., None] | None = None,
    initargs: tuple[Any, ...] = (),
) -> list[Result]:
    """`function` over every item, in order, spread over processes when there are many.

    `initializer` hands each process, once, what every item shares.
    """
    if len(items) < PARALLEL_MAP_MINIMUM:
        if initializer is not None:
            initializer(*initargs)
        return [function(item) for item in items]
    with ProcessPoolExecutor(
        max_workers=parallel_workers(),
        initializer=initializer,
        initargs=initargs,
    ) as executor:
        return list(executor.map(function, items, chunksize=64))


def _listening_port(pid: int) -> int | None:
    """The TCP port the process listens on, once it has bound one."""
    for connection in psutil.Process(pid).net_connections(kind="tcp"):
        if connection.status == psutil.CONN_LISTEN:
            return int(connection.laddr.port)
    return None


# The one Pandoc the compiler runs, pinned by release and digest. Pandoc 3.6 put
# `wikilink` in a link's title and 3.10 puts it in its classes, which is what the
# transclusion pass reads; on the older one every `[[card-id]]` stayed an ordinary
# link and every page transcluded nothing. Resolving `pandoc` from `PATH` made that
# depend on the caller's shell: a direct `.venv/bin/python` from a shell without
# `~/.local/bin` reached the host's 3.1.3. The pinned release is fetched once into
# the user cache and used by absolute path, so no invocation route can differ.
PANDOC_RELEASE = "3.10.2"
PANDOC_ARCHIVE_SHA256 = "c7edd535941c48be6a362081a748272837de81ae11777202d9c341d3d8261c9a"
PANDOC_ARCHIVE_URL = f"https://github.com/jgm/pandoc/releases/download/{PANDOC_RELEASE}/pandoc-{PANDOC_RELEASE}-linux-amd64.tar.gz"
PANDOC_HOME = Path.home() / ".cache" / "qualc" / f"pandoc-{PANDOC_RELEASE}"


def pandoc_executable() -> Path:
    """The pinned Pandoc binary, fetched and digest-checked on first use."""
    executable = PANDOC_HOME / "bin" / "pandoc"
    if executable.is_file():
        return executable
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise PandocBatchError(f"the pinned Pandoc {PANDOC_RELEASE} is published here for linux-amd64 only, not {platform.system()}-{platform.machine()}")
    PANDOC_HOME.parent.mkdir(parents=True, exist_ok=True)
    with open(PANDOC_HOME.parent / f"pandoc-{PANDOC_RELEASE}.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if executable.is_file():
            return executable
        with urllib.request.urlopen(PANDOC_ARCHIVE_URL, timeout=SERVER_REQUEST_TIMEOUT_SECONDS) as response:
            archive = response.read()
        digest = hashlib.sha256(archive).hexdigest()
        if digest != PANDOC_ARCHIVE_SHA256:
            raise PandocBatchError(f"{PANDOC_ARCHIVE_URL} has sha256 {digest}, expected {PANDOC_ARCHIVE_SHA256}")
        with tempfile.TemporaryDirectory(dir=PANDOC_HOME.parent) as staging:
            with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as bundle:
                bundle.extractall(staging, filter="data")
            os.replace(Path(staging) / f"pandoc-{PANDOC_RELEASE}", PANDOC_HOME)
    return executable


class PandocServer:
    """Own one native Pandoc server for a compiler invocation."""

    def __init__(self) -> None:
        self._process: subprocess.Popen[str] | None = None
        self._port: int | None = None
        self._abbreviations: str | None = None

    def __enter__(self) -> Self:
        pandoc = str(pandoc_executable())
        abbreviations = subprocess.run(
            [pandoc, "--print-default-data-file=abbreviations"],
            check=True,
            capture_output=True,
        ).stdout
        # Port 0: the kernel assigns a free port in the server's own bind. A
        # port chosen here and released for the server to bind can be handed
        # to a concurrent build in between.
        process = subprocess.Popen(
            [pandoc, "server", "--port", "0", "--timeout", str(SERVER_REQUEST_DEADLINE_SECONDS)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for _ in range(SERVER_START_ATTEMPTS):
            returncode = process.poll()
            if returncode is not None:
                stderr = process.stderr.read() if process.stderr is not None else ""
                raise PandocBatchError(f"pandoc server exited during startup ({returncode}): {stderr.strip()}")
            port = _listening_port(process.pid)
            if port is not None:
                self._process = process
                self._port = port
                self._abbreviations = base64.b64encode(abbreviations).decode()
                return self
            time.sleep(SERVER_START_INTERVAL_SECONDS)
        process.terminate()
        process.wait()
        raise PandocBatchError("pandoc server did not accept connections")

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        process = self._require_process()
        process.terminate()
        process.wait()
        self._process = None
        self._port = None
        self._abbreviations = None

    def read_markdown(
        self,
        texts: list[str],
        markdown_format: str,
        citations: Citations | None = None,
    ) -> list[PandocResult]:
        """Read markdown to a Pandoc AST, resolving citations when given a bibliography.

        The server runs in PandocPure and cannot open a file, so the bibliography
        and the style both travel in `files` and are named by path. Both are
        base64-encoded like the abbreviations: the server reads a `files` value as
        base64 whenever it parses as base64, and a bibliography that happened to do
        so was decoded to bytes and rejected as invalid UTF-8. Encoding removes the
        guess.

        The style is required rather than optional. Pandoc 3.10 cannot resolve its
        own default style under PandocPure -- it looks for `data/data/default.csl`
        and fails -- so a citeproc run without an explicit CSL fails every page.

        Every citation syntax contains `@` (https://pandoc.org/MANUAL.html#citation-syntax),
        so a text without one is read without citeproc, which otherwise parses the whole
        bibliography and style again for each document it is given.
        """
        abbreviations = self._require_abbreviations()
        plain: dict[str, object] = {"files": {"abbreviations": abbreviations}}
        citeproc = plain
        if citations is not None:
            citeproc = {
                "files": {
                    "abbreviations": abbreviations,
                    "references.yaml": base64.b64encode(citations.bibliography.encode()).decode(),
                    "style.csl": base64.b64encode(citations.style.encode()).decode(),
                },
                "citeproc": True,
                "bibliography": ["references.yaml"],
                "csl": "style.csl",
            }
        requests = []
        for text in texts:
            cites = citations is not None and "@" in text
            requests.append(
                {
                    "text": LINK_CITATIONS + text if cites else text,
                    "from": markdown_format,
                    "to": "json",
                    "standalone": True,
                    "abbreviations": "abbreviations",
                    **(citeproc if cites else plain),
                }
            )
        return self._convert(requests)

    def write_markdown(self, documents: list[str], markdown_format: str) -> list[PandocResult]:
        abbreviations = self._require_abbreviations()
        requests = [
            {
                "text": document,
                "from": "json",
                "to": markdown_format,
                "standalone": False,
                "wrap": "preserve",
                "abbreviations": "abbreviations",
                "files": {"abbreviations": abbreviations},
            }
            for document in documents
        ]
        return self._convert(requests)

    def write_html(self, documents: list[str]) -> list[PandocResult]:
        abbreviations = self._require_abbreviations()
        requests = [
            {
                "text": document,
                "from": "json",
                "to": "html",
                "standalone": False,
                "html-math-method": "mathjax",
                "syntax-highlighting": "none",
                "abbreviations": "abbreviations",
                "files": {"abbreviations": abbreviations},
            }
            for document in documents
        ]
        return self._convert(requests)

    def write_plain(self, documents: list[str]) -> list[PandocResult]:
        requests = [
            {
                "text": document,
                "from": "json",
                "to": "plain",
                "standalone": False,
                "wrap": "none",
            }
            for document in documents
        ]
        return self._convert(requests)

    def _convert(self, requests: list[dict[str, object]]) -> list[PandocResult]:
        results: list[PandocResult] = []
        for offset in range(0, len(requests), BATCH_SIZE):
            results.extend(self._request(requests[offset : offset + BATCH_SIZE], offset))
        if len(results) != len(requests):
            raise PandocBatchError(f"pandoc batch returned {len(results)} results for {len(requests)} requests")
        return results

    def _request(self, requests: list[dict[str, object]], offset: int = 0) -> list[PandocResult]:
        """Convert one batch, halving it when the server abandons the request.

        A request that outlives the server's deadline is abandoned while the
        server stays healthy, and it does so in more than one shape: an empty
        503, a response truncated in flight (``IncompleteRead``), a mangled
        status line, a reset connection. All of them mean the same thing — this
        request was too long — so the batch is retried as two halves, in order,
        until every piece fits. The recursion ends at a single document: if one
        document alone cannot be converted inside the deadline, that is a real
        failure and it is raised with the last transport error attached, never
        retried away or swallowed.
        """
        try:
            return self._post(requests)
        except urllib.error.HTTPError as error:
            if error.code != HTTP_SERVICE_UNAVAILABLE:
                raise PandocBatchError(
                    f"pandoc server answered HTTP {error.code} for a batch of {len(requests)} requests starting at {offset}"
                ) from error
            abandonment: BaseException = error
        except (http.client.HTTPException, OSError, json.JSONDecodeError) as error:
            abandonment = error
        if len(requests) > 1:
            middle = len(requests) // 2
            return self._request(requests[:middle], offset) + self._request(requests[middle:], offset + middle)
        raise PandocBatchError(
            f"request {offset} could not be converted on its own, so splitting the batch cannot help. "
            f"Observed: {_describe_transport_failure(abandonment, SERVER_REQUEST_DEADLINE_SECONDS)}"
        ) from abandonment

    def _post(self, requests: list[dict[str, object]]) -> list[PandocResult]:
        request = urllib.request.Request(
            f"http://127.0.0.1:{self._require_port()}/batch",
            data=json.dumps(requests).encode(),
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(request, timeout=SERVER_REQUEST_TIMEOUT_SECONDS) as response:
            payload: object = json.load(response)
        if not isinstance(payload, list):
            raise PandocBatchError("pandoc batch response is not a JSON array")
        return [self._decode_result(item) for item in payload]

    @staticmethod
    def _decode_result(item: object) -> PandocResult:
        if not isinstance(item, dict):
            raise PandocBatchError("pandoc conversion result is not a JSON object")
        if "error" in item:
            error = item["error"]
            if not isinstance(error, str):
                raise PandocBatchError("pandoc conversion error is not text")
            return PandocFailure(error)
        output = item["output"]
        encoded = item["base64"]
        raw_messages = item["messages"]
        if not isinstance(output, str) or encoded is not False:
            raise PandocBatchError("pandoc conversion returned an invalid text output")
        if not isinstance(raw_messages, list):
            raise PandocBatchError("pandoc conversion messages are not an array")
        messages: list[PandocMessage] = []
        for raw_message in raw_messages:
            if not isinstance(raw_message, dict):
                raise PandocBatchError("pandoc conversion message is not an object")
            message = raw_message["message"]
            verbosity = raw_message["verbosity"]
            if not isinstance(message, str) or not isinstance(verbosity, str):
                raise PandocBatchError("pandoc conversion message fields are invalid")
            messages.append(PandocMessage(message=message, verbosity=verbosity))
        return PandocOutput(output=output, messages=tuple(messages))

    def _require_process(self) -> subprocess.Popen[str]:
        if self._process is None:
            raise PandocBatchError("pandoc server is not running")
        return self._process

    def _require_port(self) -> int:
        if self._port is None:
            raise PandocBatchError("pandoc server has no active port")
        return self._port

    def _require_abbreviations(self) -> str:
        if self._abbreviations is None:
            raise PandocBatchError("pandoc server has no abbreviations resource")
        return self._abbreviations
