# TRTT-BUSINESS-OS — ERP Suite

**Intake date:** 2026-12-11  
**Scope:** ERP repositories only. This folder is reserved for the seven ERP-related repositories intended for the 2027 TRTT Voyage Master Website.

## Repository map

| Repository | Purpose | Default branch | Pinned source commit | License / gate |
|---|---|---|---|---|
| [wp-erp](https://github.com/TRTT-VOYAGE/wp-erp) | WordPress ERP core: HRM, CRM, accounting | `develop` | `71cf5c206c1beaf15014ffd13eb8f4b0464f4e2c` | GPL-3.0 declared; review required |
| [erp-pdf-invoice](https://github.com/TRTT-VOYAGE/erp-pdf-invoice) | PDF invoice/payment export | `master` | `7378df515daf934a8249664a50e1da9ed8f9c3ba` | GPL-2.0-or-later in readme; review required |
| [seeder](https://github.com/TRTT-VOYAGE/seeder) | Dummy-data seeding and WP-CLI commands | `master` | `005458284a3460077b4793ebcd8f11647237d310` | No license declaration found; HOLD |
| [erp-cleaner](https://github.com/TRTT-VOYAGE/erp-cleaner) | WP ERP cleanup utility | `master` | `e461db1cc360485eb88429a6a04c923b13bd9ce0` | No license file found; destructive behavior HOLD |
| [erp-api](https://github.com/TRTT-VOYAGE/erp-api) | API Blueprint documentation | `master` | `d86b3fd4f62d66dbee087a653a6e73b912e0c7c4` | GPL-2.0; documentation only |
| [employee-switching](https://github.com/TRTT-VOYAGE/employee-switching) | Employee/account switching plugin | `master` | `ed515b7988bf30ff059ecdb7c778432632a9a0e0` | GPL-2.0-or-later; review required |
| [erp-utils](https://github.com/TRTT-VOYAGE/erp-utils) | ERP/Pro utilities and extension metadata | `main` | `47574d25569439865d21d59fbe2e18fc70a6a41d` | GPL-2.0; add-on boundary review required |

Machine-readable source registry: [repositories.json](repositories.json).

## Important safety and licensing notes

1. **wp-erp:** its public source tree contains a tracked `.env`. It was not copied. Treat reused values as exposed; remove the file from upstream history and rotate any credentials that may still be valid.
2. **seeder:** its README warns seed/truncate operations can delete employee, department and designation data. Use disposable test data only.
3. **erp-cleaner:** activation is documented to delete WP ERP-created tables, roles and options. Do not enable on a live site; destructive-operation review, backup and explicit approval are required.
4. **Licensing:** `seeder` and `erp-cleaner` have no clear license declaration in inspected root files. Redistribution remains on hold pending rights confirmation.
5. **Compatibility/security:** dependency installation, vulnerability scan, PHP lint, WordPress integration tests, API contract tests and runtime tests have not been performed.
6. **Integration:** these repositories are not proven to be mutually compatible or a ready-to-sell unified ERP. Data model, permissions, migrations, tenant isolation, backups and supported PHP/WordPress versions need a separate integration review.

## Intake boundary and status

- This is a **reference registry**, not a merged or deployed ERP application.
- Canonical source repositories remain separate and unchanged; source files, branches, history and secrets were not copied.
- Source commit provenance recorded: **PASS**.
- Registry content: **7 repositories**.
- License/security/runtime/integration checks: **PARTIAL / NOT TESTED**.
- Production readiness: **BLOCKED / NOT VERIFIED**.
- Owner review and merge: **PENDING**.

This folder is ERP-only. bKash/payment adapters and unrelated SaaS/tools remain outside this folder.
