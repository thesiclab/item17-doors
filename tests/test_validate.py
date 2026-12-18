import json
import tempfile
import unittest
from pathlib import Path

from tools.validate import validate_template


class ValidateTemplateTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        directory = Path(work.name) / "test-door"
        directory.mkdir()
        self.manifest = directory / "door.json"
        self.readme = directory / "README.md"
        self.readme.write_text("# Test door\n", encoding="utf-8")
        self.doc = {
            "v": 2, "door": "test-door", "service": "Test", "account": "Test reader",
            "upstream": "https://api.github.com", "auth": {"type": "none"}, "users": ["session"],
            "rows": [{"id": "test-door-lookup", "methods": ["GET"], "path": {"exact": "/lookup"}, "tier": "free"}],
        }

    def validate(self):
        self.manifest.write_text(json.dumps(self.doc), encoding="utf-8")
        validate_template(self.manifest)

    def test_free_http_write_needs_its_own_explanation(self):
        self.doc["rows"][0]["methods"].append("POST")
        self.readme.write_text("free-writes: test-door-lookup -   \nfree-writes: test-door-other - It reads.\n")
        with self.assertRaisesRegex(ValueError, "free-writes: test-door-lookup"):
            self.validate()
        self.readme.write_text("free-writes: test-door-lookup - The endpoint performs a read.\n")
        self.validate()

    def test_item17_parser_rejects_overlapping_routes(self):
        self.doc["rows"].append({"id": "test-door-overlap", "methods": ["GET"],
                                 "path": {"prefix": "/lookup"}, "tier": "touch"})
        with self.assertRaisesRegex(ValueError, "overlapping method and path rows"):
            self.validate()

    def test_scrub_blocks_private_origin_addresses(self):
        for origin in ("https://192.168.0.1:8443", "https://[fd00::1]", "https://100.64.1.2", "https://foo.ts.net"):
            with self.subTest(origin=origin), self.assertRaisesRegex(ValueError, "remove it before publishing"):
                self.doc["upstream"] = origin
                self.validate()

    def test_scrub_blocks_home_paths_and_emails_in_readme(self):
        for value, reason in (("/home/example/file", "home path"), ("reader@example.org", "email address")):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                self.readme.write_text(f"Example: {value}\n", encoding="utf-8")
                self.validate()

    def test_adapters_cannot_be_submitted_as_templates(self):
        self.doc["upstream"] = "unix:/run/example/door.sock"
        with self.assertRaisesRegex(ValueError, "public HTTPS origin"):
            self.validate()
