# TRTT-BUSINESS-OS — ERP Suite

**Scope:** ERP repositories only. This folder groups seven ERP resources for the planned 2027 TRTT Voyage Master Website.

## Repository map

| Repository | Purpose | Source code | Gate |
|---|---|---|---|
| [wp-erp](https://github.com/TRTT-VOYAGE/wp-erp) | WordPress ERP core: HRM, CRM, accounting | Direct source link only; submodule HOLD pending tracked `.env` cleanup | SECURITY HOLD |
| [erp-pdf-invoice](https://github.com/TRTT-VOYAGE/erp-pdf-invoice) | PDF invoice/payment export | Git submodule under `sources/erp-pdf-invoice` | REVIEW REQUIRED |
| [seeder](https://github.com/TRTT-VOYAGE/seeder) | Dummy-data seeding and WP-CLI commands | Git submodule under `sources/seeder` | LICENSE HOLD |
| [erp-cleaner](https://github.com/TRTT-VOYAGE/erp-cleaner) | WP ERP cleanup utility | Git submodule under `sources/erp-cleaner` | LICENSE + DESTRUCTIVE HOLD |
| [erp-api](https://github.com/TRTT-VOYAGE/erp-api) | API Blueprint documentation | Git submodule under `sources/erp-api` | REVIEW REQUIRED |
| [employee-switching](https://github.com/TRTT-VOYAGE/employee-switching) | Employee/account switching plugin | Git submodule under `sources/employee-switching` | REVIEW REQUIRED |
| [erp-utils](https://github.com/TRTT-VOYAGE/erp-utils) | ERP/Pro utilities and extension metadata | Git submodule under `sources/erp-utils` | ADD-ON BOUNDARY REVIEW |

Machine-readable pinned commits and repository metadata: [repositories.json](repositories.json). Submodule configuration: [`.gitmodules`](../../.gitmodules). Detailed code-linking record: [SOURCE-CODE-IMPORT.md](SOURCE-CODE-IMPORT.md).

## How to retrieve linked source code

Clone the Godown repository with submodules enabled:

```bash
git clone --recurse-submodules https://github.com/TRTT-VOYAGE/DK-IDEAS-GODOWN.git
```

The six submodules are pinned to exact source commits. They remain independent repositories; their histories and canonical remotes are not flattened into Godown. A normal GitHub web view shows each submodule as a link to its source repository.

## Safety and licensing gates

1. **wp-erp:** the source tree contains a tracked `.env` file (same blob as `.env.example`). It is intentionally not linked as a submodule in this PR to avoid recursively pulling a potentially sensitive file into a new workspace. Treat any reused values as exposed; clean the source repository and rotate reused credentials before enabling the submodule.
2. **seeder:** no clear license declaration was found. The submodule is a pointer only; redistribution or commercial bundling remains on hold pending rights confirmation. Its seed/truncate operations can delete employee, department and designation data.
3. **erp-cleaner:** no clear license declaration was found, and activation is documented to delete WP ERP-created tables, roles and options. Do not activate on a live site. Rights and destructive-operation reviews are required.
4. **Other linked projects:** preserve each source license and attribution. Review dependencies, bundled fonts/assets, third-party notices and WP ERP Pro/proprietary boundaries before redistribution or product bundling.
5. **Compatibility/security:** dependency installation, vulnerability scan, PHP lint, WordPress integration tests, API contract tests and runtime tests have not been performed.

## Status

- Six source repositories linked as pinned Git submodules: **PASS (reference linkage only)**.
- wp-erp submodule: **HOLD — tracked .env risk**.
- seeder / erp-cleaner redistribution: **HOLD — license not declared**.
- Source code copied into Godown: **NO** — submodules reference canonical source repos without duplicating their contents.
- Integration, security and runtime tests: **NOT TESTED**.
- Production readiness: **BLOCKED / NOT VERIFIED**.

This folder is ERP-only. bKash/payment adapters and unrelated SaaS/tools remain outside this folder.
