# Chronicle 006 — Structured Resource Intake Guard — 2026-12-06

## Objective
Add a reusable, machine-validated intake format to the private Godown so resource capture consistently records purpose, source provenance, rights status, review evidence, and owner-approval state.

## Changes on the feature branch
- Added a reusable JSON intake template and one example first-party idea record.
- Added a standard-library Python validator with strict field allowlists.
- Added fail-closed checks for source URLs, full source commit SHAs, license uncertainty, review gates, owner approval, implementation, and OS-AI transfer.
- Added 12 unit tests and a path-scoped GitHub Actions workflow.
- Added usage and governance instructions in intake/README.md.

## Governance boundary
- Template defaults remain HOLD, PENDING, NOT_PROMOTED, and NOT_TRANSFERRED.
- Missing, unknown, and NOASSERTION license states cannot be approved for reuse.
- Reuse approval itself requires explicit owner approval and all required review gates to PASS.
- No source repository was modified. No imported source code or assets were copied or executed.
- No OS-AI transfer, publishing, deployment, secret access, or production setting change occurred.

## Verification
- Feature branch was created from Godown main 2fbab54d1c32673c68c2014b641aac180011d508.
- First test run exposed two incorrect test assertions; the validator/template checks themselves passed. The assertions were corrected in a follow-up commit.
- Intake workflow run 47622061519 completed SUCCESS; template validation PASS, example validation PASS, and 11/12 unit tests PASS on implementation commit 5f3a5ff3ce38de1264bcf501e1e18b0feae672f7.
- Registry/audit workflow run 47622061495 completed SUCCESS on the same implementation commit.
- Exact-PR-head reruns: intake workflow 47622146421 SUCCESS with 12/12 tests; registry/audit workflow 47622146245 SUCCESS, both on commit a64165e525158f697c5a91c6b856743d1d51087b.
- All seven changed files were fetched back from the PR branch after the test correction and verification addendum — PASS.
- PR #38 remains OPEN, mergeable, and unmerged pending Owner review.
- Existing PRs #37 and #33 were left unchanged.
