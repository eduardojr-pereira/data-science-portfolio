"""Responsibility: Exercise the snapshot contract with in-memory HTTP fixtures.
Boundaries: No external network, actual datasets or scientific execution.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from dataclasses import replace

from data_acquisition.snapshots import Resource, _acquire, verify_snapshot


class Response(BytesIO):
    def __init__(self, content=b"sample", headers=None, url="https://example.invalid/data"):
        super().__init__(content)
        self.headers = headers if headers is not None else {"Content-Length": str(len(content))}
        self.url = url

    def geturl(self):
        return self.url

    def getcode(self):
        return 200


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.resource = Resource("sample", "v1", "data", "https://example.invalid/data", "sample.csv", "https://example.invalid/terms", "Synthetic fixture", 20)

    def run_acquire(self, resource=None, opener=lambda *_: Response(), attempts=1):
        return _acquire(resource or self.resource, self.root, timeout=1, attempts=attempts, opener=opener)

    def test_https_syntax(self):
        for url in ('https://bad host/path', 'https://example.invalid/\x7f', 'https://example.invalid/\\path',
                    'https://example.invalid:bad', 'https://example.invalid:65536', 'https://@example.invalid', 'https://user:pass@example.invalid'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                replace(self.resource, url=url)
        self.assertEqual(replace(self.resource, url='https://example.invalid/a%20b?x=1').url,
                         'https://example.invalid/a%20b?x=1')

    def test_receipt_field_types(self):
        import json
        path = self.run_acquire()
        target = path / 'receipt.json'
        original = verify_snapshot(path, self.resource)
        for key, value in (('format_version', True), ('format_version', 1.0), ('resource', []),
                           ('size_bytes', float(original['size_bytes'])), ('size_bytes', True),
                           ('sha256', []), ('resolved_url', None)):
            target.write_text(json.dumps({**original, key: value}), encoding='utf-8')
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                verify_snapshot(path, self.resource)
        target.write_text('[]', encoding='utf-8')
        with self.assertRaises(ValueError):
            verify_snapshot(path, self.resource)
        target.write_text(json.dumps(original), encoding='utf-8')
        self.assertEqual(verify_snapshot(path, self.resource), original)

    def test_snapshot_and_offline_pin(self):
        path = self.run_acquire()
        receipt = verify_snapshot(path, self.resource)
        self.assertEqual(receipt["sha256"], sha256(b"sample").hexdigest())
        pinned = replace(self.resource, expected_sha256=receipt["sha256"])
        self.assertEqual(self.run_acquire(pinned, lambda *_: self.fail("network")), path)

    def test_changed_bytes_preserve_old_snapshot(self):
        old = self.run_acquire()
        new = self.run_acquire(opener=lambda *_: Response(b"different"))
        self.assertNotEqual(old, new)
        self.assertEqual((old / "sample.csv").read_bytes(), b"sample")

    def test_identical_bytes_reuse(self):
        self.assertEqual(self.run_acquire(), self.run_acquire())

    def test_tamper_rejected(self):
        path = self.run_acquire()
        (path / "sample.csv").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            verify_snapshot(path, self.resource)

    def test_invalid_contract(self):
        for field, value in [("source_id", "../escape"), ("filename", "../x"), ("url", "http://example.invalid"), ("max_bytes", 0), ("expected_sha256", "bad")]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                replace(self.resource, **{field: value})

    def test_invalid_downloads_cleanup(self):
        cases = [lambda: Response(b"", {}), lambda: Response(b"x" * 21, {}), lambda: Response(b"a", {"Content-Length": "2"}), lambda: Response(url="http://example.invalid/data"), lambda: Response(headers={"Content-Encoding": "gzip"})]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                self.run_acquire(opener=lambda *_: case())
            self.assertFalse(list(self.root.rglob(".acquiring-*")))
            self.assertFalse(list(self.root.rglob("receipt.json")))

    def test_expected_hash_mismatch(self):
        with self.assertRaises(ValueError):
            self.run_acquire(replace(self.resource, expected_sha256="0" * 64))
        self.assertFalse(list(self.root.rglob("receipt.json")))

    def test_retry_transient_http(self):
        calls = []
        body = BytesIO(b"Unavailable")
        def opener(*_):
            calls.append(1)
            if len(calls) == 1:
                raise HTTPError(self.resource.url, 503, "Unavailable", {}, body)
            return Response()
        with patch("data_acquisition.snapshots.time.sleep"):
            self.run_acquire(opener=opener, attempts=2)
        self.assertEqual(len(calls), 2)
        self.assertTrue(body.closed)

    def test_no_retry_permanent_http(self):
        calls = []
        body = BytesIO(b"Missing")
        def opener(*_):
            calls.append(1)
            raise HTTPError(self.resource.url, 404, "Missing", {}, body)
        with self.assertRaises(HTTPError):
            self.run_acquire(opener=opener, attempts=3)
        self.assertEqual(len(calls), 1)
        self.assertTrue(body.closed)

    def test_symlink_parent_rejected(self):
        other = self.root / "other"
        other.mkdir()
        (self.root / "sample").symlink_to(other, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.run_acquire()

    def test_resource_identity_mismatch(self):
        path = self.run_acquire()
        with self.assertRaises(ValueError):
            verify_snapshot(path, replace(self.resource, url="https://example.invalid/other"))

    def test_stricter_size_rejected(self):
        path = self.run_acquire()
        with self.assertRaises(ValueError):
            verify_snapshot(path, replace(self.resource, max_bytes=1))


if __name__ == "__main__":
    unittest.main()
