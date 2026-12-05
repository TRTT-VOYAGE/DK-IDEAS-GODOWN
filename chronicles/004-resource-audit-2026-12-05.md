# Chronicle 004 — Phase 2 Resource Provenance and Risk Audit

**Date:** 2026-12-05  
**Repository:** TRTT-VOYAGE/DK-IDEAS-GODOWN  
**Base main commit:** a9978af324910a8347d4ae8f748c9e628a00c8be  
**Audit branch:** audit/resource-provenance-security-review-20261205

## Scope

Initial evidence audit of all 30 registered repositories. Live GitHub repository metadata, root-level license files, upstream fork comparisons, and the Godown module tree were inspected.

This is not a legal opinion, complete README review, source-code review, dependency audit, vulnerability scan, or runtime integration test.

## Findings

- 30 resources reviewed: 5 first-party and 25 forks.
- 18 forks are behind their upstream default branch; 7 are commit-identical; 0 are ahead.
- Forks are behind by a combined 14,007 upstream commits.
- Two forks have no root LICENSE file visible in their default-branch root: Premium-blogger-templates and plugins.
- n8n uses the Sustainable Use License for covered files and a separate Enterprise License for .ee files; the terms restrict production use and commercial redistribution.
- firecrawl is AGPL-3.0; gatherpress is GPL-2.0.
- Three exact-name duplicate imports already exist under modules/forked: stitch-skills, security-audit-skill, instagram-agent-skill.
- OpenMausBot NOTICE identifies adapted T3 Code and other third-party components; dependency-level attribution review remains required.
- The five first-party repositories have root license files, but their scope differs: four use a scoped MIT grant for original first-party work; the Private Vault is explicitly proprietary and grants no general reuse permission.

## Decisions

All 30 resources remain **HOLD** for code reuse. No resource is marked APPROVED or REJECTED in this initial pass. This avoids treating a top-level license as proof that every file, asset, dependency or copied component is clear.

- README content review: PARTIAL / NOT COMPLETE.
- Dependency review: NOT TESTED.
- Security/vulnerability scan: NOT TESTED.
- Runtime/integration tests: NOT TESTED.
- OS-AI transfers: 0.

## Exact evidence

- Machine-readable findings: registry/resource-audit.json
- Validator: scripts/validate_resource_audit.py
- Upstream comparisons: GitHub compare API, upstream default branch compared with the TRTT-VOYAGE fork default branch; per-resource ahead/behind counts are recorded in the JSON. Individual comparison URLs and immutable compared commit SHAs were NOT_RECORDED in this initial pass and must be captured before a later approval decision.
- License file paths and blob SHAs are recorded where found.
- Duplicate paths were read from the Godown main recursive Git tree.

## Safety boundary

No source repository was modified. No imported code was executed or copied. No license approval, deployment, publishing, or OS-AI transfer occurred. All work is confined to this Godown feature branch pending owner review.
