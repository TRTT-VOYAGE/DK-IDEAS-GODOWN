#!/usr/bin/env python3
"""Validate the Phase 2 resource audit without third-party dependencies."""
from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "registry" / "resource-audit.json"

def validate() -> list[str]:
    data = json.loads(AUDIT.read_text(encoding="utf-8"))
    errors: list[str] = []
    records = data.get("records")
    if not isinstance(records, list) or len(records) != 30:
        errors.append("expected exactly 30 resource audit records")
        records = records if isinstance(records, list) else []
    names = [item.get("name") for item in records]
    if len(names) != len(set(names)):
        errors.append("duplicate resource names in audit")
    for item in records:
        name = item.get("name", "<unnamed>")
        if item.get("reuse_decision") != "HOLD":
            errors.append(f"{name}: reuse decision must remain HOLD until full review")
        if item.get("os_ai_status") != "NOT_TRANSFERRED":
            errors.append(f"{name}: OS-AI status must remain NOT_TRANSFERRED")
        if item.get("dependency_review") != "NOT_TESTED":
            errors.append(f"{name}: dependency review must remain NOT_TESTED")
        if item.get("security_review") != "NOT_TESTED":
            errors.append(f"{name}: security review must remain NOT_TESTED")
        if item.get("source_class") == "fork":
            if not item.get("upstream_repository"):
                errors.append(f"{name}: fork must identify upstream repository")
            if item.get("ahead_by") != 0:
                errors.append(f"{name}: unexpected fork commits ahead of upstream")
            if item.get("upstream_comparison") not in {"identical", "behind"}:
                errors.append(f"{name}: invalid upstream comparison")
        elif item.get("source_class") == "first_party":
            if item.get("upstream_comparison") != "NOT_APPLICABLE":
                errors.append(f"{name}: first-party comparison must be NOT_APPLICABLE")
        else:
            errors.append(f"{name}: invalid source_class")
    summary = data.get("summary", {})
    forks = [item for item in records if item.get("source_class") == "fork"]
    identical = sum(item.get("upstream_comparison") == "identical" for item in forks)
    behind = sum(item.get("upstream_comparison") == "behind" for item in forks)
    missing = sum(item.get("license_review") == "missing_root_license" for item in records)
    duplicates = sum(len(item.get("exact_duplicate_module_paths", [])) for item in records)
    if summary.get("total") != len(records):
        errors.append("summary.total mismatch")
    if summary.get("forks") != len(forks):
        errors.append("summary.forks mismatch")
    if summary.get("fork_identical_to_upstream") != identical:
        errors.append("summary.fork_identical_to_upstream mismatch")
    if summary.get("forks_behind_upstream") != behind:
        errors.append("summary.forks_behind_upstream mismatch")
    if summary.get("missing_root_license") != missing:
        errors.append("summary.missing_root_license mismatch")
    if summary.get("exact_duplicate_module_paths") != duplicates:
        errors.append("summary.exact_duplicate_module_paths mismatch")
    if summary.get("reuse_approved") != 0 or summary.get("reuse_hold") != len(records):
        errors.append("summary reuse decisions must remain all HOLD")
    if summary.get("os_ai_transfers") != 0:
        errors.append("OS-AI transfer count must remain zero")
    if summary.get("security_review") != "NOT_TESTED" or summary.get("dependency_review") != "NOT_TESTED":
        errors.append("security/dependency review claims must remain NOT_TESTED")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: 30 audit records, upstream comparisons, HOLD decisions, duplicate counts, and NOT_TESTED boundaries validated.")
