# Chronicle 006 — Structured Resource Intake Guard — 2026-12-06

## Objective
Add a reusable, machine-validated intake format to the private Godown so resource capture consistently records purpose, source provenance, rights status, review evidence, and owner-approval state.

## Changes on the feature branch
- Added a reusable JSON intake template and one example first-party idea record.
- Added a standard-library Python validator with strict field allowlists.
- Added fail-closed checks for source URLs, full source commit SHAs, license uncertainty, review gates, owner approval, implementation, and OS-AI transfer.
- Added 11 unit tests and a path-scoped GitHub Actions workflow.
- Added usage and governance instructions in intake/README.md.

## Governance boundary
- Template defaults remain HOLD, PENDING, NOT_PROMOTED, and NOT_TRANSFERRED.
- Missing, unknown, and NOASSERTION license states cannot be approved for reuse.
- No source repository was modified. No imported source code or assets were copied or executed.
- No OS-AI transfer, publishing, deployment, secret access, or production setting change occurred.

## Verification
- Feature branch was created from Godown main 2fbab54d1c32673c68c2014b641aac180011d508.
- First test run exposed two incorrect test assertions; the validator/template checks themselves passed. The assertions were corrected in a follow-up commit.
- Latest intake workflow run 47622061519 completed SUCCESS on head 5f3a5ff3ce38de1264bcf501e1e18b0feae672f7.
- Template validation PASS; example record validation PASS; 11/11 unit tests PASS.
- Existing registry/audit workflow run 47622061495 completed SUCCESS on the same head.
- PR #38 remains OPEN and unmerged pending Owner review.
- All seven changed files were read back from the feature branch before the test-only correction; final read-back will be checked against the PR head.
