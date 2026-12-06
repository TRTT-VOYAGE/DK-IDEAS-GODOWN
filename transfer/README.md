# OS-AI Transfer Readiness

**Workspace:** `TRTT-VOYAGE/DK-IDEAS-GODOWN`  
**Destination:** `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`  
**Snapshot:** 2026-12-06

## Purpose

This package prepares an auditable transfer queue from the Godown registry into OS-AI. It is an inventory and governance gate only. It does not copy, import, execute, publish, or deploy source code.

## Current evidence

- Source registry: 29 transfer candidates (4 first-party, 25 forks); the OS-AI destination itself is excluded.
- Destination repository identity and metadata access: VERIFIED.
- Candidate-level transfer approvals: 0.
- Transferred candidates: 0.
- License reuse decisions: NOT_APPROVED until full license and notice review.
- Source-code, dependency, security, and integration reviews: NOT TESTED unless separate evidence is recorded.

## Files

- `os-ai-transfer-manifest.json` — candidate-by-candidate transfer gates and current state.
- `../scripts/validate_transfer_manifest.py` — dependency-free structural and safety validator.

## Required gates per candidate

1. README and source-tree review.
2. Full LICENSE, NOTICE, attribution, and applicable fork obligations review.
3. Upstream provenance and fork-divergence review.
4. Security, dependency, workflow, script, and secrets-exposure review.
5. Duplicate and OS-AI architecture compatibility review.
6. Explicit owner approval of the repository and exact paths.
7. A separate scoped implementation PR for approved paths.

## Safety invariants

- Every candidate remains `NOT_APPROVED` and `NOT_TRANSFERRED`.
- `approved_paths` remains empty until a later approval record exists.
- API-reported SPDX metadata is not legal clearance.
- No imported code is executed as part of this preparation.
- No source repository, Godown source file, or OS-AI main-branch file is modified by this manifest.
- Any missing evidence remains HOLD; the validator must fail closed if an entry is accidentally marked approved or transferred.
