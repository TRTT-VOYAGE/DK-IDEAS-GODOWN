# Chronicle 005 — Phase 2B Root Evidence Inventory — 2026-12-05

## Scope
Created a root-file discovery inventory for all 30 resources registered in `registry/selected-repositories.json`. GitHub REST root contents listings were inspected on each repository's default branch. This is a discovery pass, not a content audit or approval.

## Evidence-backed findings
- README file present at repository root for 30/30 resources.
- Root LICENSE/COPYING file present for 28/30; `Premium-blogger-templates` and `plugins` have no root license file in the inspected root listing.
- SECURITY.md present for 18/30.
- NOTICE present for 3/30: `claude-mem`, `impeccable`, and `OpenMausBot`.
- At least one recognized root dependency manifest or lockfile present for 17/30.
- Inventory records per-repository presence states and the discovery limitations.

## Validation
- Added `registry/phase-2b-root-evidence-inventory.json`.
- Added `scripts/validate_phase_2b_inventory.py`.
- Extended `.github/workflows/registry-validation.yml` to validate this inventory alongside the existing registry and Phase 2 audit validators.
- Validator requires exact coverage of the 30 selected resources, derives summary counts from evidence lists, and enforces NOT_TESTED boundaries and zero reuse approvals/transfers.

## Explicit non-claims
- README content review: NOT TESTED. Presence only.
- Dependency audit / lockfile integrity / license attribution analysis: NOT TESTED.
- Security or vulnerability scan: NOT TESTED.
- SECURITY.md presence is not a security certification.
- NOTICE absence does not prove no third-party attribution obligations.
- Root listings do not include nested files, monorepo packages, vendored code, submodules, or asset-level licensing.
- No source code was copied, executed, or transferred.
- All 30 reuse decisions remain HOLD; OS-AI transfers remain zero.

## Next review stage
Read README, license, NOTICE, security policy and dependency manifests in scoped batches; record exact blob SHAs and findings before considering any resource-level decision change.
