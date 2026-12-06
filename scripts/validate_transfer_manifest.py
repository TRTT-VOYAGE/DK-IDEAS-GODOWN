#!/usr/bin/env python3
"""Validate the preparation-only OS-AI transfer manifest (stdlib only)."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "transfer" / "os-ai-transfer-manifest.json"


def validate() -> list[str]:
    errors: list[str] = []
    with MANIFEST.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    if data.get("schema_version") != "1.0.0":
        errors.append("manifest schema_version must be 1.0.0")
    source = data.get("source_registry", {})
    if source.get("repository") != "TRTT-VOYAGE/DK-IDEAS-GODOWN":
        errors.append("unexpected source registry repository")
    destination = data.get("destination", {})
    if destination.get("repository") != "TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS":
        errors.append("unexpected OS-AI destination")
    if destination.get("code_transfer_status") != "NOT_PERFORMED":
        errors.append("preparation manifest must not claim code transfer")

    repos = data.get("repositories")
    if not isinstance(repos, list) or len(repos) != 29:
        errors.append("expected exactly 29 transfer candidate records")
        repos = repos if isinstance(repos, list) else []

    ids: set[str] = set()
    names: set[str] = set()
    for item in repos:
        label = item.get("name", "<unnamed>")
        repo_id = item.get("repository_id")
        if not isinstance(repo_id, str) or not repo_id.isdigit():
            errors.append(f"{label}: repository_id must be a numeric string")
        elif repo_id in ids:
            errors.append(f"{label}: duplicate repository_id")
        ids.add(repo_id)
        if label in names:
            errors.append(f"{label}: duplicate repository name")
        names.add(label)
        if item.get("reuse_decision") != "NOT_APPROVED":
            errors.append(f"{label}: reuse decision must remain NOT_APPROVED")
        if item.get("transfer_decision") != "NOT_APPROVED":
            errors.append(f"{label}: transfer decision must remain NOT_APPROVED")
        if item.get("os_ai_status") != "NOT_TRANSFERRED":
            errors.append(f"{label}: OS-AI status must remain NOT_TRANSFERRED")
        if item.get("approved_paths") != []:
            errors.append(f"{label}: approved_paths must remain empty")
        if not item.get("github_url", "").startswith("https://github.com/TRTT-VOYAGE/"):
            errors.append(f"{label}: invalid canonical source URL")
        if item.get("fork") and not item.get("upstream_url"):
            errors.append(f"{label}: fork is missing upstream_url")
        if not item.get("required_reviews"):
            errors.append(f"{label}: required review gates are missing")

    totals = data.get("totals", {})
    if totals.get("candidates") != len(repos):
        errors.append("totals.candidates does not match manifest length")
    if totals.get("first_party") != sum(item.get("source_class") == "first_party" for item in repos):
        errors.append("totals.first_party does not match candidate records")
    if totals.get("forks") != sum(item.get("source_class") == "fork" for item in repos):
        errors.append("totals.forks does not match candidate records")
    if totals.get("transfer_approved") != 0 or totals.get("transferred") != 0:
        errors.append("preparation manifest must contain zero approvals and zero transfers")

    if len(ids) != len(repos) or len(names) != len(repos):
        errors.append("candidate identities must be unique")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: 29 transfer candidates; destination excluded; all approvals, paths and transfer states remain safely gated.")
