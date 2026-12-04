# TRTT Voyage Affiliate Compass

A TRTT-owned planning and operations workspace for organizing affiliate partners, tracked links, campaigns, content placements, and provider-reported performance observations.

Affiliate Compass is designed to complement affiliate-provider dashboards—not to replace them or claim provider functionality that has not been implemented.

## Scope

- Maintain a clear registry of approved affiliate links and their destinations.
- Connect campaigns and content placements to the links they use.
- Preserve metric provenance, measurement periods, units, and capture dates.
- Support editorial, disclosure, privacy, and link-retirement checks.
- Keep provider credentials out of source control.

## Operating guide

See the [Affiliate Operations Playbook](docs/AFFILIATE-OPERATIONS-PLAYBOOK.md) for the proposed record model, link lifecycle, measurement rules, editorial checks, privacy safeguards, and operational checklist.

## Current implementation status

This repository currently contains governance and planning documentation. A working database, Travelpayouts API integration, automated data import, analytics dashboard, or production service is **not yet verified** by this documentation change. Do not interpret the playbook as evidence that those capabilities are live.

## Data integrity

- Travelpayouts remains the source of truth for provider-side reporting.
- Clicks, bookings, commissions, and paid earnings are distinct metrics.
- Missing or unverified values must not be reported as zero.
- Never invent rates, prices, conversion results, or revenue.
- Keep TRTT Voyage data separate from other brands and partner accounts.

## Governance

DIAMOND RAJA is the human owner and approval authority. DIAMOND KING performs scoped work on feature branches and submits pull requests for review. No direct writes to the default branch, secret exposure, or unapproved production publication.

Website: https://trttvoyage.com

**TRTT Voyage — Explore Beyond. Discover Everything.**
