import unittest
from pathlib import Path
from scripts.validate_sovereign_theme import validate
class SovereignThemeTests(unittest.TestCase):
    def test_mobile_public_window_and_legacy_contract(self):
        self.assertEqual(validate(),20)

    def test_gitlab_mirror_is_manual_only(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/sync-gitlab-mirror.yml").read_text(encoding="utf-8")
        self.assertIn("  workflow_dispatch:", workflow)
        self.assertNotIn("  push:", workflow)
        self.assertNotIn("  schedule:", workflow)

if __name__=="__main__": unittest.main()
