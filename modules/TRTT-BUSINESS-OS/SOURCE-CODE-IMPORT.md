# TRTT-BUSINESS-OS — Source Code Linking Record

**Change:** Add pinned Git submodules for six ERP repositories.  
**Base:** Godown PR #71 merge commit `ea100f3b8bef3a099d4b01c62c1e14e2c572742e`.

## Source pointers

| Repository | Pinned commit | Submodule path | Gate |
|---|---|---|---|
| erp-pdf-invoice | `7378df515daf934a8249664a50e1da9ed8f9c3ba` | `sources/erp-pdf-invoice` | REVIEW |
| seeder | `005458284a3460077b4793ebcd8f11647237d310` | `sources/seeder` | LICENSE HOLD |
| erp-cleaner | `e461db1cc360485eb88429a6a04c923b13bd9ce0` | `sources/erp-cleaner` | LICENSE + DESTRUCTIVE HOLD |
| erp-api | `d86b3fd4f62d66dbee087a653a6e73b912e0c7c4` | `sources/erp-api` | REVIEW |
| employee-switching | `ed515b7988bf30ff059ecdb7c778432632a9a0e0` | `sources/employee-switching` | REVIEW |
| erp-utils | `47574d25569439865d21d59fbe2e18fc70a6a41d` | `sources/erp-utils` | ADD-ON BOUNDARY REVIEW |

## Explicit exclusions

- **wp-erp** is not added as a submodule because its pinned source tree contains a tracked `.env` file. Link only after the source owner removes the file from the active tree, verifies it contains no usable secrets, and rotates any reused credentials. The canonical source link remains in the suite registry.
- No repository content is copied into Godown by this change. Git submodule entries point to exact commits in the original repositories.
- Submodule pointers do not merge source histories or establish that the components are compatible.
- No dependency installation, security scan, PHP lint, integration test, API test or runtime test was run.

## Retrieval

Use `git clone --recurse-submodules` to populate the six linked source trees locally. The submodule commit pins make each source version reproducible.

## Status

- Six pinned submodule pointers: **PROPOSED IN PR**.
- wp-erp: **HOLD — SECURITY**.
- seeder and erp-cleaner: **HOLD — LICENSE / SAFETY**.
- Production readiness: **BLOCKED / NOT VERIFIED**.
