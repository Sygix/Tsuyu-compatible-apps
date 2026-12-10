import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_catalog import validate


class CatalogPagesTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        evidence = self.root / "verification"
        evidence.mkdir()
        (evidence / "org.example.tvapp.md").write_text("Synthetic verification fixture.\n", encoding="utf-8")

    def check_url(self, url):
        feed = {
            "schemaVersion": 1,
            "apps": [{
                "packageName": "org.example.tvapp",
                "name": "TV App",
                "summary": "Uses Tsuyu on TV.",
                "url": url,
            }],
        }
        (self.root / "apps.json").write_text(json.dumps(feed), encoding="utf-8")
        validate(self.root)

    def test_accepts_normalized_landing_pages(self):
        for url in [
            "https://example.org/listing",
            "HTTPS://example.org:443/archive.apk/../listing",
            "https://example.org/aplicación",
        ]:
            with self.subTest(url=url):
                self.check_url(url)

    def test_rejects_pages_that_the_app_cannot_use(self):
        for url in [
            "https://-example.org/project",
            "https://example.org/project page",
            "https://example.org/" + "é" * 200,
            "https://example.org/release%2eapk;download",
            "https://example.org/release.apk%C2%A0",
            "https://example.org/release.ap%E2%84%AA%C2%A0",
        ]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.check_url(url)


if __name__ == "__main__":
    unittest.main()
