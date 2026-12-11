# bKash Fork Intake Record

- Intake date: 2026-12-11
- Item type: Third-party fork / preserved source snapshot
- TRTT fork: https://github.com/TRTT-VOYAGE/bkash
- Upstream source: https://github.com/Shipu/bkash
- Upstream maintainer: Shipu Ahamed
- Confirmed fork relationship: yes (`fork: true` in GitHub repository metadata)
- Captured source default branch: `master`
- Captured source HEAD: `f534abfc8d2762e6294e77b09817f331e1df8e46`
- Source commit date: 2021-04-05
- Latest push reported by GitHub at intake: 2023-04-14
- Licence: MIT; upstream `LICENSE` credits © 2019 Shipu Ahamed.
- Package metadata: `shipu/bkash`; PHP `>=5.6`; dependency `nahid/apiz` `4.*`.
- Snapshot location: [modules/forked/bkash-source](./bkash-source/)
- Snapshot contents: 41 tracked files copied from the captured fork tree; source paths preserved beneath `modules/forked/bkash-source/`.
- Snapshot method: Git blob content copied into this repository; original upstream commit history is not replicated.
- Intended relevance: research reference for a future Bangladesh bKash payment integration.
- Snapshot status: COPIED TO INTAKE BRANCH; awaiting Owner review/merge.
- Integrity status: source file list and blob identifiers captured from the fork tree; post-commit read-back verification pending.
- Technical status: NOT TESTED. No claim of production readiness or current merchant/API authorization.
- Reuse status: MIT permits reuse subject to preserving the copyright and permission notice. Confirm licence compatibility and review security, dependency health, current bKash API compatibility, and commercial use before adapting.
- Promotion status: BLOCKED pending Owner approval, current API compatibility review, dependency/security review, payment-flow tests, and product scope.

## Provenance and preservation boundary

This repository is a fork of Shipu Ahamed's project, not original TRTT code. The upstream source remains unchanged. The snapshot preserves the 41 files present in the captured fork tree, including the upstream README and MIT LICENSE. It does not claim that the original Git history, tags, issues, releases, or subsequent upstream changes have been imported. Keep the upstream attribution and MIT notice with any future copied or adapted material.
