"""Responsibility: Acquire and verify bounded, immutable HTTPS file snapshots.
Boundaries: No archive extraction, scheduling, publication or scientific validation.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

CHUNK_SIZE = 1024 * 1024
FORMAT_VERSION = 1
RETRYABLE_HTTP = {408, 429, 500, 502, 503, 504}
TOKEN = re.compile(r"[a-z0-9][a-z0-9_-]{0,127}\Z")
FILENAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,199}\Z")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")


def _https(url: str) -> None:
    if not isinstance(url, str) or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in url) or "\\" in url:
        raise ValueError("Invalid HTTPS URL syntax")
    parts = urlsplit(url)
    if (parts.scheme != "https" or not parts.hostname or parts.username is not None or parts.password is not None
            or parts.fragment or parts.netloc.endswith(":") or (parts.port is not None and not 0 < parts.port <= 65535)):
        raise ValueError("Expected an HTTPS URL without credentials or fragment")


@dataclass(frozen=True)
class Resource:
    source_id: str
    release: str
    resource_id: str
    url: str
    filename: str
    terms_url: str
    attribution: str
    max_bytes: int
    expected_sha256: str | None = None

    def __post_init__(self) -> None:
        for value in (self.source_id, self.release, self.resource_id):
            if not isinstance(value, str) or not TOKEN.fullmatch(value):
                raise ValueError("Invalid source, release or resource identifier")
        if not isinstance(self.filename, str) or not FILENAME.fullmatch(self.filename) or self.filename == "receipt.json":
            raise ValueError("Invalid resource filename")
        _https(self.url)
        _https(self.terms_url)
        if not isinstance(self.attribution, str) or not self.attribution.strip():
            raise ValueError("Attribution is required")
        if type(self.max_bytes) is not int or self.max_bytes <= 0:
            raise ValueError("Positive byte limit is required")
        if self.expected_sha256 is not None and not DIGEST.fullmatch(self.expected_sha256):
            raise ValueError("Invalid expected SHA-256")


class _HTTPSRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        _https(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _open(url: str, timeout: float):
    request = Request(url, headers={"User-Agent": "PortfolioDataAcquisition/1", "Accept-Encoding": "identity"})
    return build_opener(_HTTPSRedirect()).open(request, timeout=timeout)


def _hash_file(path: Path) -> tuple[str, int]:
    digest = sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
            size += len(chunk)
            digest.update(chunk)
    return digest.hexdigest(), size


def verify_snapshot(path: Path, resource: Resource) -> dict:
    """Validate an existing snapshot against the supplied resource and bytes."""
    path = Path(path)
    data = path / resource.filename
    receipt_path = path / "receipt.json"
    if path.is_symlink() or data.is_symlink() or receipt_path.is_symlink():
        raise ValueError("Symlinked snapshot entries are not supported")
    if {item.name for item in path.iterdir()} != {resource.filename, "receipt.json"}:
        raise ValueError("Unexpected snapshot entries")
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if not isinstance(receipt, dict) or type(receipt.get("format_version")) is not int or receipt["format_version"] != FORMAT_VERSION:
        raise ValueError("Unsupported receipt version")
    recorded = receipt.get("resource")
    if not isinstance(recorded, dict) or type(receipt.get("size_bytes")) is not int or not isinstance(receipt.get("sha256"), str) or not DIGEST.fullmatch(receipt["sha256"]) or not isinstance(receipt.get("resolved_url"), str):
        raise ValueError("Invalid snapshot receipt fields")
    # The same resource may later be pinned or given a stricter byte limit.
    identity = ("source_id", "release", "resource_id", "url", "filename", "terms_url", "attribution")
    if any(recorded.get(key) != getattr(resource, key) for key in identity):
        raise ValueError("Resource identity mismatch")
    digest, size = _hash_file(data)
    if digest != receipt.get("sha256") or size != receipt.get("size_bytes") or path.name != digest:
        raise ValueError("Snapshot integrity mismatch")
    if size <= 0 or size > resource.max_bytes:
        raise ValueError("Snapshot size outside permitted bounds")
    if resource.expected_sha256 and digest != resource.expected_sha256:
        raise ValueError("Snapshot does not match expected SHA-256")
    _https(receipt["resolved_url"])
    return receipt


def _download(resource: Resource, destination: Path, timeout: float, opener) -> dict:
    digest = sha256()
    size = 0
    with opener(resource.url, timeout) as response:
        resolved_url = response.geturl()
        _https(resolved_url)
        if response.getcode() != 200:
            raise ValueError("Expected a complete HTTP 200 response")
        if response.headers.get("Content-Encoding", "identity").lower() != "identity":
            raise ValueError("Unexpected content encoding")
        length = response.headers.get("Content-Length")
        declared = int(length) if length is not None else None
        if declared is not None and not 0 < declared <= resource.max_bytes:
            raise ValueError("Declared content length outside permitted bounds")
        with destination.open("xb") as stream:
            while chunk := response.read(CHUNK_SIZE):
                size += len(chunk)
                if size > resource.max_bytes:
                    raise ValueError("Download exceeded permitted byte limit")
                stream.write(chunk)
                digest.update(chunk)
        if size == 0 or (declared is not None and declared != size):
            raise ValueError("Empty or incomplete download")
        actual = digest.hexdigest()
        if resource.expected_sha256 and actual != resource.expected_sha256:
            raise ValueError("Download does not match expected SHA-256")
        return {"format_version": FORMAT_VERSION, "resource": asdict(resource),
                "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
                "resolved_url": resolved_url, "etag": response.headers.get("ETag"),
                "last_modified": response.headers.get("Last-Modified"),
                "size_bytes": size, "sha256": actual}


def acquire(resource: Resource, root: Path, *, timeout: float = 30.0, attempts: int = 3) -> Path:
    """Explicit acquisition; a pinned, verified snapshot can be reused offline."""
    return _acquire(resource, root, timeout=timeout, attempts=attempts, opener=_open)


def _acquire(resource: Resource, root: Path, *, timeout: float, attempts: int, opener) -> Path:
    if not 0 < timeout <= 300 or type(attempts) is not int or not 1 <= attempts <= 5:
        raise ValueError("Invalid timeout or retry count")
    root = Path(root).expanduser().resolve()
    parent = root / resource.source_id / resource.release / resource.resource_id
    # The storage root must be private and trusted; reject unexpected symlink paths.
    if not parent.resolve().is_relative_to(root) or parent.resolve() != parent:
        raise ValueError("Snapshot parent must remain inside the storage root")
    parent.mkdir(parents=True, exist_ok=True)
    if resource.expected_sha256:
        pinned = parent / resource.expected_sha256
        if pinned.exists() or pinned.is_symlink():
            verify_snapshot(pinned, resource)
            return pinned
    for attempt in range(attempts):
        stage = Path(tempfile.mkdtemp(prefix=".acquiring-", dir=parent))
        try:
            receipt = _download(resource, stage / resource.filename, timeout, opener)
            final = parent / receipt["sha256"]
            (stage / "receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            # An exclusive sibling lock prevents concurrent writers from replacing a snapshot.
            lock = parent / (".lock-" + receipt["sha256"])
            lock.mkdir()
            try:
                if final.exists() or final.is_symlink():
                    verify_snapshot(final, resource)
                    return final
                stage.rename(final)
                verify_snapshot(final, resource)
                return final
            finally:
                lock.rmdir()
        except HTTPError as exc:
            # HTTPError owns a response body even when the request failed.
            exc.close()
            if exc.code not in RETRYABLE_HTTP or attempt + 1 == attempts:
                raise
        except (URLError, TimeoutError, ConnectionError):
            if attempt + 1 == attempts:
                raise
        finally:
            if stage.exists():
                shutil.rmtree(stage)
        time.sleep(min(2 ** attempt, 4))
    raise RuntimeError("Acquisition exhausted retries")
