import unittest
from scripts.validate_theme_upgrade import validate

class ThemeUpgradeTests(unittest.TestCase):
    def test_candidate_contract(self):
        self.assertEqual(validate(), 20)

if __name__ == "__main__":
    unittest.main()
