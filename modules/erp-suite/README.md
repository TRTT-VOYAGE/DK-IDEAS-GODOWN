# TRTT Voyage ERP Suite — Godown Intake

**Intake date:** 2026-12-11  
**Purpose:** Preserve seven related TRTT-VOYAGE ERP repositories as a grouped resource set for the planned 2027 Master Website.

## Intake boundary

This folder is a **source registry and provenance index**, not a merged ERP application. The seven canonical repositories remain separate and unchanged. This PR does not copy their source files, install dependencies, activate plugins, deploy services, or connect a live database.

Two repositories have particularly large trees (WP ERP ~41.5 MB and PDF Invoice ~34.7 MB). The registry records exact default-branch commit SHAs so future snapshots can be reproduced without duplicating large repositories now.

## Repository map

| Repository | Purpose | Default branch | Tree entries | License status | Intake status |
|---|---|---:|---:|---|---|
| [wp-erp](https://github.com/TRTT-VOYAGE/wp-erp) | WordPress ERP core: HRM, CRM, accounting | `develop` | 2,274 | GPL-3.0 declared in Composer | REVIEW REQUIRED |
| [erp-pdf-invoice](https://github.com/TRTT-VOYAGE/erp-pdf-invoice) | PDF invoice/payment export extension | `master` | 92 | GPL-2.0-or-later in readme | REVIEW REQUIRED |
| [seeder](https://github.com/TRTT-VOYAGE/seeder) | Dummy-data seeding and WP-CLI commands | `master` | 11 | No license declaration found | HOLD — LICENSE |
| [erp-cleaner](https://github.com/TRTT-VOYAGE/erp-cleaner) | WP ERP data/table cleanup plugin | `master` | 2 | No license file found | HOLD — DESTRUCTIVE |
| [erp-api](https://github.com/TRTT-VOYAGE/erp-api) | API Blueprint documentation | `master` | 51 | GPL-2.0 LICENSE; docs tooling says MIT | REVIEW REQUIRED |
| [employee-switching](https://github.com/TRTT-VOYAGE/employee-switching) | WordPress employee/account switching | `master` | 4 | GPL-2.0-or-later | REVIEW REQUIRED |
| [erp-utils](https://github.com/TRTT-VOYAGE/erp-utils) | WP ERP/Pro utilities and extension metadata | `main` | 6 | GPL-2.0 | REVIEW REQUIRED |

Exact commit/tree references and findings are stored in [repositories.json](repositories.json).

## Safety and licensing findings

1. **wp-erp:** the public source tree contains a tracked `.env` file. It was deliberately excluded from this intake. The file appears to contain local/test configuration; nevertheless, treat any reused values as exposed, remove the file from upstream history, and rotate any credentials that may still be valid. Do not copy secrets into Godown.
2. **seeder:** its README warns that operations can delete existing employee, department and designation data. Test only against disposable data.
3. **erp-cleaner:** its README explicitly describes deletion of WP ERP-created tables, roles and options on activation. Keep blocked from production activation pending a destructive-operation audit.
4. **Licensing:** `seeder` and `erp-cleaner` have no clear license declaration in the inspected root files. Keep them on hold until ownership and redistribution rights are confirmed.
5. **Compatibility/security:** no dependency installation, vulnerability scan, PHP lint, WordPress integration test, API contract test or runtime test was run during this registry intake.
6. **Productization:** these repositories are related, but this does not prove they are mutually compatible or form a ready-to-sell unified ERP. Architecture, data model, permissions, migrations, tenant isolation, backups and supported PHP/WordPress versions need a separate integration review.

## Planned Master Website grouping

The 2027 website may present this as one **ERP Suite** category with separate capabilities (core ERP, invoicing, API documentation, data tools, employee switching and utilities). Do not advertise all modules as production-ready until each gate is passed.

## Status

- Repository ownership/access: **PASS** — all seven are under `TRTT-VOYAGE`, public, and readable through the connected GitHub access.
- Source provenance: **PASS** — default branches and exact commit SHAs recorded.
- Source snapshot copied: **NOT DONE** — intentionally deferred; this intake is reference-only.
- Secrets copied: **NO**.
- License review: **PARTIAL** — two repositories held for missing license declarations.
- Runtime/security/integration tests: **NOT TESTED**.
- Production readiness: **BLOCKED / NOT VERIFIED**.
- Owner merge: **PENDING**.

No source repository, branch, file or history was deleted or modified by this intake.
