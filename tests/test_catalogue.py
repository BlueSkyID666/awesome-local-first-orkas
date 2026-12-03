import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, MagicMock

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render import DATA, ROOT, render, validate
from check_links import classify_link, update_entry


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_readmes_current(self):
        validate(self.data)
        for lang, file in (("en", "README.md"), ("ru", "README.ru.md")):
            self.assertEqual(render(self.data, lang), (ROOT / file).read_text(encoding="utf-8"))

    def test_duplicate_rejected(self):
        if not self.data["entries"]:
            self.skipTest("No entries yet")
        self.data["entries"].append(copy.deepcopy(self.data["entries"][0]))
        with self.assertRaises(ValueError):
            validate(self.data)


class LinkTests(unittest.TestCase):
    now = datetime(2026, 12, 3, tzinfo=timezone.utc)

    def session(self, head, get=200):
        session = Mock()
        for method, code in ((session.head, head), (session.get, get)):
            response = MagicMock()
            response.__enter__.return_value.status_code = code
            method.return_value = response
        return session

    def entry(self, stage="active", previous="active"):
        return {"url": "https://example.com", "stage": stage, "status": previous}

    def test_get_fallback(self):
        session = self.session(405, 200)
        self.assertEqual(classify_link("https://example.com", session), ("ok", "200"))
        session.get.assert_called_once()

    def test_dead_only_on_confirmed_404_or_410(self):
        for code in (404, 410):
            e, _ = update_entry(self.entry(), self.now, self.session(code, code))
            self.assertEqual(e["status"], "dead")
        e, _ = update_entry(self.entry(), self.now, self.session(404, 200))
        self.assertEqual(e["status"], "active")

    def test_rate_limit_and_timeout_do_not_mark_dead(self):
        e, _ = update_entry(self.entry("beta", "beta"), self.now, self.session(429, 429))
        self.assertEqual(e["status"], "beta")
        session = self.session(200)
        session.head.side_effect = requests.Timeout()
        self.assertEqual(classify_link("https://example.com", session)[0], "unknown")

    def test_recovered_link(self):
        e, _ = update_entry({**self.entry(previous="dead"), "link_state": "dead"}, self.now, self.session(200))
        self.assertEqual(e["status"], "active")

    def test_maintenance_stale_and_archived(self):
        for archived, status in ((False, "stale"), (True, "archived")):
            e = {**self.entry(), "repo": "example/demo"}
            session = self.session(200)
            session.get.return_value.status_code = 200
            session.get.return_value.json.return_value = {"pushed_at": "2024-01-01T00:00:00Z", "archived": archived}
            new, _ = update_entry(e, self.now, session)
            self.assertEqual(new["status"], status)

    def test_fresh_repo_restores_stale(self):
        e = {**self.entry(previous="stale"), "repo": "example/demo"}
        session = self.session(200)
        session.get.return_value.status_code = 200
        session.get.return_value.json.return_value = {"pushed_at": "2026-11-01T00:00:00Z", "archived": False}
        new, _ = update_entry(e, self.now, session)
        self.assertEqual(new["status"], "active")

    def test_failed_api_preserves_archived_metadata(self):
        e = {**self.entry(previous="archived"), "repo": "example/demo",
             "github": {"pushed_at": "2026-11-01T00:00:00+00:00", "archived": True}}
        session = self.session(200)
        session.get.return_value.status_code = 403
        new, _ = update_entry(e, self.now, session)
        self.assertEqual(new["status"], "archived")


if __name__ == "__main__":
    unittest.main()
