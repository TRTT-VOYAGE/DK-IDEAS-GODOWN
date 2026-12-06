import copy
import json
import unittest
from pathlib import Path

from scripts.validate_intake_record import validate

ROOT = Path(__file__).resolve().parents[1]
RECORD_PATH = ROOT / "intake" / "records" / "DRDK-INTAKE-001.json"
TEMPLATE_PATH = ROOT / "intake" / "templates" / "resource-intake.template.json"


class IntakeRecordValidationTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(RECORD_PATH.read_text(encoding="utf-8"))
        self.template = json.loads(TEMPLATE_PATH.read_text(encoding="utf-8"))

    def test_owner_authored_idea_record_is_valid_but_not_approved(self):
        self.assertEqual(validate(self.record), [])
        self.assertEqual(self.record["governance"]["reuse_decision"], "HOLD")
        self.assertEqual(self.record["governance"]["os_ai_transfer_status"], "NOT_TRANSFERRED")

    def test_template_is_valid_only_in_template_mode(self):
        self.assertEqual(validate(self.template, template=True), [])
        self.assertTrue(any("template placeholder" in error for error in validate(self.template)))

    def test_unknown_top_level_field_fails_closed(self):
        item = copy.deepcopy(self.record)
        item["api_token"] = "never-accept"
        self.assertIn("top-level keys must match the strict intake allowlist", validate(item))

    def test_external_source_requires_https_url(self):
        item = copy.deepcopy(self.record)
        item["item_type"] = "repository"
        item["provenance"]["source_class"] = "fork"
        item["source"]["url"] = "http://github.com/example/repo"
        self.assertTrue(any("must use HTTPS" in error for error in validate(item)))

    def test_embedded_credentials_are_rejected(self):
        item = copy.deepcopy(self.record)
        item["source"]["url"] = "https://user:password@example.com/repo"
        self.assertTrue(any("embedded credentials" in error for error in validate(item)))

    def test_unverified_license_cannot_be_approved_for_reuse(self):
        item = copy.deepcopy(self.record)
        item["provenance"]["license_status"] = "UNKNOWN"
        item["governance"]["reuse_decision"] = "APPROVED"
        self.assertTrue(any("license status" in error for error in validate(item)))

    def test_reuse_approval_requires_owner_approval(self):
        item = copy.deepcopy(self.record)
        item["provenance"]["license_status"] = "VERIFIED"
        item["governance"]["reuse_decision"] = "APPROVED"
        for gate in ("license", "security", "dependencies", "privacy", "duplicate_check"):
            item["review"][gate] = "PASS"
        self.assertTrue(any("without explicit owner approval" in error for error in validate(item)))

    def test_reuse_approval_passes_with_owner_approval_and_all_gates(self):
        item = copy.deepcopy(self.record)
        item["provenance"]["license_status"] = "VERIFIED"
        item["governance"]["reuse_decision"] = "APPROVED"
        item["governance"]["owner_approval"] = "APPROVED"
        for gate in ("license", "security", "dependencies", "privacy", "duplicate_check"):
            item["review"][gate] = "PASS"
        self.assertEqual(validate(item), [])

    def test_reuse_approval_requires_all_review_gates(self):
        item = copy.deepcopy(self.record)
        item["provenance"]["license_status"] = "VERIFIED"
        item["governance"]["reuse_decision"] = "APPROVED"
        item["governance"]["owner_approval"] = "APPROVED"
        self.assertTrue(any("review.security=PASS" in error for error in validate(item)))

    def test_implementation_requires_owner_approval(self):
        item = copy.deepcopy(self.record)
        item["governance"]["promotion_status"] = "IMPLEMENTED"
        self.assertTrue(any("explicit owner approval" in error for error in validate(item)))

    def test_transfer_requires_approval_and_completed_gates(self):
        item = copy.deepcopy(self.record)
        item["governance"]["os_ai_transfer_status"] = "TRANSFERRED"
        self.assertTrue(any("without explicit owner approval" in error for error in validate(item)))

    def test_source_commit_must_be_full_git_sha(self):
        item = copy.deepcopy(self.record)
        item["source"]["source_commit"] = "abc123"
        self.assertTrue(any("40-character lowercase Git SHA" in error for error in validate(item)))

    def test_empty_purpose_field_is_rejected(self):
        item = copy.deepcopy(self.record)
        item["purpose"]["problem"] = " "
        self.assertTrue(any("purpose.problem is required" in error for error in validate(item)))


if __name__ == "__main__":
    unittest.main()
