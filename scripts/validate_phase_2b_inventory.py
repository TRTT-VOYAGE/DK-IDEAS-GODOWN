#!/usr/bin/env python3
"""Validate Phase 2B root-file discovery evidence without implying content approval."""
from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "selected-repositories.json"
INVENTORY = ROOT / "registry" / "phase-2b-root-evidence-inventory.json"


def validate() -> list[str]:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    errors: list[str] = []
    selected = {item["name"] for item in registry["repositories"]}
    records = data.get("per_repository", [])
    names = [item.get("name") for item in records]
    if len(records) != 30 or set(names) != selected or len(names) != len(set(names)):
        errors.append("per_repository must contain exactly the 30 unique selected resources")
    lists = data.get("evidence_lists", {})
    totals = data.get("totals", {})
    expected = {
        "repositories": len(records),
        "readme_present": len(lists.get("readme_present", [])),
        "root_license_present": len(records) - len(lists.get("root_license_missing", [])),
        "security_policy_present": len(lists.get("security_policy_present", [])),
        "notice_present": len(lists.get("notice_present", [])),
        "dependency_manifest_present": len(lists.get("dependency_manifest_present", [])),
    }
    for key, value in expected.items():
        if totals.get(key) != value:
            errors.append(f"totals.{key}: expected {value}, got {totals.get(key)}")
    if set(lists.get("readme_present", [])) != selected:
        errors.append("README presence list must cover all selected resources")
    for key in ("root_license_missing", "security_policy_present", "notice_present", "dependency_manifest_present"):
        if not set(lists.get(key, [])).issubset(selected):
            errors.append(f"{key} contains an unregistered repository")
    if totals.get("readme_content_review") != "NOT_TESTED":
        errors.append("README content review must remain NOT_TESTED")
    if totals.get("dependency_audit") != "NOT_TESTED":
        errors.append("dependency audit must remain NOT_TESTED")
    if totals.get("security_scan") != "NOT_TESTED":
        errors.append("security scan must remain NOT_TESTED")
    if totals.get("reuse_approved") != 0 or totals.get("os_ai_transfers") != 0:
        errors.append("inventory cannot approve reuse or claim OS-AI transfers")
    for item in records:
        if item.get("name") in lists.get("root_license_missing", []) and item.get("license") != "MISSING_AT_ROOT":
            errors.append(f"{item.get('name')}: missing root license status mismatch")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: Phase 2B inventory matches all 30 registered resources; evidence counts and NOT_TESTED/zero-transfer boundaries validated.")
