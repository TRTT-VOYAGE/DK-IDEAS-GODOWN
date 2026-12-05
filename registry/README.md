# Selected Resource Registry

**Owner:** Abu Taher  
**Workspace:** Private staging warehouse — DR-DK Ideas Godown  
**Snapshot:** 2026-12-05

## Purpose

This directory records 30 selected GitHub repositories and the selected technology/platform references. Repository IDs, names, visibility, default branches, archived state, fork flags, upstream parents and API-reported license identifiers were checked live on 2026-12-05.

This is an inventory and review queue, not code migration, security certification, license clearance or a working integration.

## Files

- selected-repositories.json — machine-readable inventory of 30 repositories.
- technology-stack.json — selected technology and platform references with connection status explicit.
- ../scripts/validate_registry.py — dependency-free structural validator.

## Inventory facts

- 30 selected repositories: 5 first-party and 25 forks.
- All 30 repository identities and GitHub metadata were verified live on 2026-12-05.
- Fork parents and API-reported license identifiers are recorded where returned.
- A reported SPDX identifier is not a full legal review. NOASSERTION or a missing license record is not permission to reuse.
- firecrawl reports AGPL-3.0; gatherpress reports GPL-2.0; n8n reports NOASSERTION and has separate fair-code terms. These require specific compatibility review before adoption.
- Five first-party repositories report NOASSERTION through the GitHub license API; root license files and ownership scope still need manual inspection.

## Promotion lifecycle

REGISTERED_CANDIDATE → README_AND_SOURCE_REVIEW → LICENSE_AND_NOTICE_REVIEW → SECURITY_AND_DEPENDENCY_REVIEW → DUPLICATE_CHECK → OWNER_APPROVAL → OS_AI_TRANSFER_PLAN → IMPLEMENTATION_PR

Any missing evidence remains HOLD. No source code is copied by this registry change.

## Separation and safety

1. Keep source repositories and their Git histories intact.
2. Keep fork snapshots and imported material isolated from first-party work.
3. Do not execute imported workflows or scripts merely because they are present.
4. Do not place secrets, tokens, private keys or personal data in registry files.
5. The Godown remains the staging and evidence warehouse. A later transfer into DR-DK SOVEREIGN AI OS requires a separate scoped manifest and review.
6. GitHub is not bypassed: changes remain branch/PR-based, with tests and read-back. If a GitHub integration fails, record the exact failure and use a safe repair path rather than claiming success.

## Status vocabulary

- PASS — exact check completed and evidence exists.
- FAIL — check ran and failed.
- NOT TESTED — no execution evidence.
- BLOCKED — required permission, source or dependency is unavailable.
- PENDING — queued for review, not complete.
