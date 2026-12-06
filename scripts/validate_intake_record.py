#!/usr/bin/env python3
"""Fail-closed validator for structured Godown resource-intake records."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

TOP_KEYS = {
    "schema_version", "intake_id", "item_type", "title", "source",
    "purpose", "provenance", "review", "governance", "notes",
}
NESTED_KEYS = {
    "source": {"url", "author_or_maintainer", "source_commit"},
    "purpose": {"problem", "intended_user", "proposed_value"},
    "provenance": {
        "source_class", "license_status", "license_name", "license_url",
        "notice_status", "attribution_status", "commercial_use_status",
    },
    "review": {
        "readme", "license", "security", "dependencies", "privacy",
        "duplicate_check",
    },
    "governance": {
        "reuse_decision", "owner_approval", "promotion_status",
        "os_ai_transfer_status",
    },
}
ITEM_TYPES = {"idea", "repository", "reference", "experiment", "archive"}
SOURCE_CLASSES = {"first_party", "fork", "upstream", "external_reference", "not_applicable"}
LICENSE_STATUSES = {"VERIFIED", "MISSING", "NOASSERTION", "UNKNOWN", "NOT_APPLICABLE"}
NOTICE_STATUSES = {"PRESENT", "MISSING", "NOT_REQUIRED", "UNKNOWN", "NOT_APPLICABLE"}
ATTRIBUTION_STATUSES = {"REQUIRED", "NOT_REQUIRED", "UNKNOWN", "NOT_APPLICABLE"}
COMMERCIAL_STATUSES = {"ALLOWED", "RESTRICTED", "PROHIBITED", "UNKNOWN", "NOT_APPLICABLE"}
REVIEW_STATUSES = {"PASS", "FAIL", "NOT_TESTED", "BLOCKED"}
REUSE_DECISIONS = {"APPROVED", "HOLD", "REJECTED"}
OWNER_APPROVALS = {"APPROVED", "PENDING", "REJECTED"}
PROMOTION_STATUSES = {"NOT_PROMOTED", "PLAN_ONLY", "IMPLEMENTED"}
TRANSFER_STATUSES = {"NOT_TRANSFERRED", "PROPOSED", "TRANSFERRED"}
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
REQUIRED_REVIEW_GATES = {"license", "security", "dependencies", "privacy", "duplicate_check"}


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _has_placeholder(value: object) -> bool:
    if isinstance(value, str):
        lowered = value.strip().lower()
        return "replace_me" in lowered or lowered.startswith("replace with")
    if isinstance(value, dict):
        return any(_has_placeholder(item) for item in value.values())
    if isinstance(value, list):
        return any(_has_placeholder(item) for item in value)
    return False


def validate(record: dict, *, template: bool = False) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]

    if set(record) != TOP_KEYS:
        errors.append("top-level keys must match the strict intake allowlist")

    for key, allowed in NESTED_KEYS.items():
        value = record.get(key)
        if not isinstance(value, dict):
            errors.append(f"{key} must be an object")
        elif set(value) != allowed:
            errors.append(f"{key} keys must match the strict allowlist")

    if record.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    intake_id = record.get("intake_id")
    if not _nonempty(intake_id):
        errors.append("intake_id is required")
    elif template:
        if not intake_id.startswith("TEMPLATE-"):
            errors.append("template intake_id must start with TEMPLATE-")
    elif intake_id.startswith("TEMPLATE-"):
        errors.append("template placeholder cannot be used as a real intake record")

    if record.get("item_type") not in ITEM_TYPES:
        errors.append("item_type is invalid")
    if not _nonempty(record.get("title")):
        errors.append("title is required")
    if not isinstance(record.get("notes"), list) or not all(_nonempty(note) for note in record.get("notes", [])):
        errors.append("notes must be a list of non-empty strings")

    source = record.get("source") if isinstance(record.get("source"), dict) else {}
    url = source.get("url")
    source_class = (record.get("provenance") or {}).get("source_class") if isinstance(record.get("provenance"), dict) else None
    needs_source = record.get("item_type") in {"repository", "reference", "archive"} or source_class in {"fork", "upstream", "external_reference"}
    if needs_source and not _nonempty(url):
        errors.append("source.url must be an HTTPS URL for repository/reference/archive and external-source records")
    if url is not None:
        if not _nonempty(url):
            errors.append("source.url must be null or a valid HTTPS URL")
        else:
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                errors.append("source.url must use HTTPS and must not contain embedded credentials")
    author = source.get("author_or_maintainer")
    if author is not None and not _nonempty(author):
        errors.append("source.author_or_maintainer must be null or a non-empty string")
    commit = source.get("source_commit")
    if commit is not None and (not isinstance(commit, str) or not SHA_RE.fullmatch(commit)):
        errors.append("source.source_commit must be null or a 40-character lowercase Git SHA")

    purpose = record.get("purpose") if isinstance(record.get("purpose"), dict) else {}
    for key in ("problem", "intended_user", "proposed_value"):
        if not _nonempty(purpose.get(key)):
            errors.append(f"purpose.{key} is required")

    provenance = record.get("provenance") if isinstance(record.get("provenance"), dict) else {}
    enums = {
        "source_class": SOURCE_CLASSES,
        "license_status": LICENSE_STATUSES,
        "notice_status": NOTICE_STATUSES,
        "attribution_status": ATTRIBUTION_STATUSES,
        "commercial_use_status": COMMERCIAL_STATUSES,
    }
    for key, allowed in enums.items():
        if provenance.get(key) not in allowed:
            errors.append(f"provenance.{key} is invalid")
    for key in ("license_name", "license_url"):
        value = provenance.get(key)
        if value is not None and not _nonempty(value):
            errors.append(f"provenance.{key} must be null or a non-empty string")
    license_url = provenance.get("license_url")
    if license_url is not None:
        parsed = urlsplit(license_url) if isinstance(license_url, str) else None
        if not parsed or parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            errors.append("provenance.license_url must be a credential-free HTTPS URL")

    review = record.get("review") if isinstance(record.get("review"), dict) else {}
    for key in NESTED_KEYS["review"]:
        if review.get(key) not in REVIEW_STATUSES:
            errors.append(f"review.{key} must be PASS, FAIL, NOT_TESTED, or BLOCKED")

    governance = record.get("governance") if isinstance(record.get("governance"), dict) else {}
    governance_enums = {
        "reuse_decision": REUSE_DECISIONS,
        "owner_approval": OWNER_APPROVALS,
        "promotion_status": PROMOTION_STATUSES,
        "os_ai_transfer_status": TRANSFER_STATUSES,
    }
    for key, allowed in governance_enums.items():
        if governance.get(key) not in allowed:
            errors.append(f"governance.{key} is invalid")

    license_status = provenance.get("license_status")
    reuse = governance.get("reuse_decision")
    approval = governance.get("owner_approval")
    promotion = governance.get("promotion_status")
    transfer = governance.get("os_ai_transfer_status")

    if license_status in {"MISSING", "NOASSERTION", "UNKNOWN"} and reuse == "APPROVED":
        errors.append("reuse cannot be APPROVED while license status is missing, NOASSERTION, or unknown")
    if reuse == "APPROVED":
        if approval != "APPROVED":
            errors.append("reuse cannot be APPROVED without explicit owner approval")
        if license_status not in {"VERIFIED", "NOT_APPLICABLE"}:
            errors.append("reuse approval requires VERIFIED or NOT_APPLICABLE license status")
        for gate in REQUIRED_REVIEW_GATES:
            if review.get(gate) != "PASS":
                errors.append(f"reuse approval requires review.{gate}=PASS")
    if approval != "APPROVED" and promotion == "IMPLEMENTED":
        errors.append("promotion cannot be IMPLEMENTED without explicit owner approval")
    if approval != "APPROVED" and transfer == "TRANSFERRED":
        errors.append("OS-AI transfer cannot be TRANSFERRED without explicit owner approval")
    if transfer == "TRANSFERRED":
        if reuse != "APPROVED" or promotion != "IMPLEMENTED":
            errors.append("OS-AI transfer requires approved reuse and implemented promotion")
        if any(review.get(gate) != "PASS" for gate in REQUIRED_REVIEW_GATES):
            errors.append("OS-AI transfer requires all license/security/dependency/privacy/duplicate gates to PASS")
    if template:
        if reuse != "HOLD" or approval != "PENDING" or promotion != "NOT_PROMOTED" or transfer != "NOT_TRANSFERRED":
            errors.append("template must retain HOLD/PENDING/NOT_PROMOTED/NOT_TRANSFERRED defaults")
        if not _has_placeholder(record):
            errors.append("template must visibly retain replaceable placeholder content")
    elif _has_placeholder(record):
        errors.append("real intake record contains unresolved placeholder text")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="JSON intake record to validate")
    parser.add_argument("--template", action="store_true", help="validate a deliberately incomplete template")
    args = parser.parse_args()
    try:
        record = json.loads(args.path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read valid JSON from {args.path}: {exc}")
        return 1
    errors = validate(record, template=args.template)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    label = "template" if args.template else "record"
    print(f"PASS: {label} {args.path} satisfies the fail-closed Godown intake contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
