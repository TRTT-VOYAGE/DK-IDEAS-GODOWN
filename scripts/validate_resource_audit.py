#!/usr/bin/env python3
"""Validate the Phase 2 audit against the authoritative selected-resource registry."""
from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "selected-repositories.json"
AUDIT = ROOT / "registry" / "resource-audit.json"


def validate() -> list[str]:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    data = json.loads(AUDIT.read_text(encoding="utf-8"))
    errors: list[str] = []
    selected = registry.get("repositories")
    records = data.get("records")
    if not isinstance(selected, list) or len(selected) != 30:
        errors.append("selected registry must contain exactly 30 repositories")
        selected = selected if isinstance(selected, list) else []
    if not isinstance(records, list) or len(records) != 30:
        errors.append("expected exactly 30 resource audit records")
        records = records if isinstance(records, list) else []

    expected = {item.get("name"): item.get("source_class") for item in selected}
    names = [item.get("name") for item in records]
    if len(names) != len(set(names)):
        errors.append("duplicate resource names in audit")
    if set(names) != set(expected):
        errors.append("audit resource names do not exactly match selected registry")
    for item in records:
        name = item.get("name", "<unnamed>")
        if item.get("source_class") != expected.get(name):
            errors.append(f"{name}: source_class differs from selected registry")
        if item.get("reuse_decision") != "HOLD":
            errors.append(f"{name}: reuse decision must remain HOLD until full review")
        if item.get("os_ai_status") != "NOT_TRANSFERRED":
            errors.append(f"{name}: OS-AI status must remain NOT_TRANSFERRED")
        if item.get("dependency_review") != "NOT_TESTED":
            errors.append(f"{name}: dependency review must remain NOT_TESTED")
        if item.get("security_review") != "NOT_TESTED":
            errors.append(f"{name}: security review must remain NOT_TESTED")
        if not item.get("license_review"):
            errors.append(f"{name}: license review status is required")
        if item.get("source_class") == "fork":
            if not item.get("upstream_repository"):
                errors.append(f"{name}: fork must identify upstream repository")
            if item.get("ahead_by") != 0:
                errors.append(f"{name}: unexpected fork commits ahead of upstream")
            if item.get("behind_by") is None or item.get("behind_by") < 0:
                errors.append(f"{name}: invalid behind_by comparison count")
            if item.get("upstream_comparison") not in {"identical", "behind"}:
                errors.append(f"{name}: invalid upstream comparison")
        elif item.get("source_class") == "first_party":
            if item.get("upstream_comparison") != "NOT_APPLICABLE":
                errors.append(f"{name}: first-party comparison must be NOT_APPLICABLE")
        else:
            errors.append(f"{name}: invalid source_class")

    summary = data.get("summary", {})
    forks = [item for item in records if item.get("source_class") == "fork"]
    first_party = [item for item in records if item.get("source_class") == "first_party"]
    identical = sum(item.get("upstream_comparison") == "identical" for item in forks)
    behind = sum(item.get("upstream_comparison") == "behind" for item in forks)
    behind_total = sum(item.get("behind_by", 0) for item in forks)
    ahead = sum(item.get("ahead_by", 0) > 0 for item in forks)
    missing = sum(item.get("license_review") == "missing_root_license" for item in records)
    duplicates = sum(len(item.get("exact_duplicate_module_paths", [])) for item in records)
    expected_summary = {
        "total": len(records),
        "first_party": len(first_party),
        "forks": len(forks),
        "fork_identical_to_upstream": identical,
        "forks_behind_upstream": behind,
        "forks_ahead_of_upstream": ahead,
        "fork_behind_commit_total": behind_total,
        "missing_root_license": missing,
        "exact_duplicate_module_paths": duplicates,
        "reuse_approved": 0,
        "reuse_hold": len(records),
        "reuse_rejected": 0,
        "os_ai_transfers": 0,
    }
    for key, value in expected_summary.items():
        if summary.get(key) != value:
            errors.append(f"summary.{key} mismatch: expected {value}, got {summary.get(key)}")
    if summary.get("security_review") != "NOT_TESTED" or summary.get("dependency_review") != "NOT_TESTED":
        errors.append("security/dependency review claims must remain NOT_TESTED")
    if summary.get("readme_content_review") != "PARTIAL_NOT_COMPLETE":
        errors.append("README review must remain explicitly incomplete")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: audit matches all 30 selected resources; provenance classes, upstream counts, HOLD decisions, duplicate counts, and NOT_TESTED boundaries validated.")
