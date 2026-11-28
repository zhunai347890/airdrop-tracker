"""Unit tests for the research journal."""
import tempfile
import unittest
from pathlib import Path

from src.airdrop_tracker import AirdropRecord, AirdropTracker


class TestAirdropTracker(unittest.TestCase):
    def test_add_and_persist(self):
        with tempfile.TemporaryDirectory() as d:
            tracker = AirdropTracker(str(Path(d) / "data.json"))
            tracker.add(AirdropRecord("demo", "11155111", "2026-01-01", "public data", "watching"))
            reloaded = AirdropTracker(str(Path(d) / "data.json"))
            self.assertEqual(len(reloaded.records), 1)

    def test_summary_counts_statuses(self):
        with tempfile.TemporaryDirectory() as d:
            tracker = AirdropTracker(str(Path(d) / "data.json"))
            tracker.add(AirdropRecord("a", "1", "2026-01-01", "", "watching"))
            tracker.add(AirdropRecord("b", "1", "2026-01-01", "", "reviewed"))
            self.assertEqual(tracker.summary(), {"watching": 1, "reviewed": 1})

    def test_csv_export(self):
        with tempfile.TemporaryDirectory() as d:
            tracker = AirdropTracker(str(Path(d) / "data.json"))
            tracker.add(AirdropRecord("a", "1", "2026-01-01"))
            out = tracker.export_csv(str(Path(d) / "report.csv"))
            self.assertIn("project", Path(out).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
