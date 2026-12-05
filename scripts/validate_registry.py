#!/usr/bin/env python3
"""Validate the Godown selected-resource registry using Python stdlib only."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REPO_FILE = ROOT / "registry" / "selected-repositories.json"
TECH_FILE = ROOT / "registry" / "technology-stack.json"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate() -> list[str]:
    errors: list[str] = []
    data = load_json(REPO_FILE)
    tech = load_json(TECH_FILE)

    if data.get("schema_version") != "1.0.0":
        errors.append("repository registry schema_version must be 1.0.0")
    repos = data.get("repositories")
    if not isinstance(repos, list) or len(repos) != 30:
        errors.append("expected exactly 30 selected repositories")
        repos = repos if isinstance(repos, list) else []

    ids: set[str] = set()
    names: set[str] = set()
    for item in repos:
        label = item.get("name", "<unnamed>")
        repo_id = item.get("repository_id")
        if not isinstance(repo_id, str) or not repo_id.isdigit():
            errors.append(f"{label}: repository_id must be a numeric string")
        elif repo_id in ids:
            errors.append(f"{label}: duplicate repository_id {repo_id}")
        else:
            ids.add(repo_id)
        if label in names:
            errors.append(f"{label}: duplicate repository name")
        names.add(label)
        if not item.get("github_url", "").startswith("https://github.com/TRTT-VOYAGE/"):
            errors.append(f"{label}: invalid canonical GitHub URL")
        if not item.get("default_branch"):
            errors.append(f"{label}: default_branch is required")
        if item.get("archived") is not False:
            errors.append(f"{label}: expected non-archived repository at snapshot")
        if item.get("fork") and not item.get("upstream_url"):
            errors.append(f"{label}: fork must have an upstream URL")
        if not item.get("fork") and item.get("upstream_url") is not None:
            errors.append(f"{label}: first-party repository must not have upstream URL")
        if item.get("license", {}).get("reuse_decision") != "NOT_APPROVED":
            errors.append(f"{label}: registry must not pre-approve license reuse")
        if item.get("os_ai_status") != "NOT_TRANSFERRED":
            errors.append(f"{label}: OS-AI transfer status must remain explicit")

    if tech.get("schema_version") != "1.0.0":
        errors.append("technology registry schema_version must be 1.0.0")
    tech_items = tech.get("items")
    if not isinstance(tech_items, list) or not tech_items:
        errors.append("technology registry must contain at least one item")
        tech_items = tech_items if isinstance(tech_items, list) else []
    tech_names = [item.get("name") for item in tech_items]
    if len(tech_names) != len(set(tech_names)):
        errors.append("technology registry contains duplicate names")
    for item in tech_items:
        if not item.get("name") or not item.get("reference_url", "").startswith("https://"):
            errors.append("each technology item needs a name and HTTPS reference URL")
        if item.get("account_or_runtime_integration") != "NOT_TESTED":
            errors.append(f"{item.get('name')}: integration must remain NOT_TESTED")

    totals = data.get("totals", {})
    if totals.get("selected_repositories") != len(repos):
        errors.append("totals.selected_repositories does not match registry length")
    if totals.get("first_party") != sum(not item.get("fork", False) for item in repos):
        errors.append("totals.first_party does not match repository entries")
    if totals.get("forks") != sum(bool(item.get("fork")) for item in repos):
        errors.append("totals.forks does not match repository entries")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: 30 repository records, provenance boundaries, and technology references validated.")
