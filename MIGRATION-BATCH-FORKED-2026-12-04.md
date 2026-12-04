# Forked Repository Migration Batch — 2026-12-04

Destination: `TRTT-VOYAGE/TRTT-VOYAGE-ASHES-FALL-KING`
Branch: `transfer/forked-five-20261204`
Transfer method: content snapshots into isolated module folders. Source repositories and source histories remain unchanged; source Git history was not transplanted.

## Included forks

| Source fork | Upstream parent | Branch | Source tree | Files | License | Destination |
|---|---|---|---|---:|---|---|
| https://github.com/TRTT-VOYAGE/security-audit-skill | https://github.com/cloudflare/security-audit-skill | main | c1c8a8c1471069fb0e188eeaff69b8e8db6564a8 | 22 | MIT | modules/forked/security-audit-skill/ |
| https://github.com/TRTT-VOYAGE/stitch-skills | https://github.com/google-labs-code/stitch-skills | main | 75f4696f162000fb69fca6a31489b5b21d47a506 | 95 | Apache-2.0 | modules/forked/stitch-skills/ |
| https://github.com/TRTT-VOYAGE/instagram-agent-skill | https://github.com/Jakeschincariol/instagram-agent-skill | main | d03c56bb598be770c60b201f94237e5d1a4268a6 | 28 | MIT | modules/forked/instagram-agent-skill/ |
| https://github.com/TRTT-VOYAGE/AvaTax-Calc-REST-PHP | https://github.com/jwasham/AvaTax-Calc-REST-PHP | master | 21e746c8906b517fbdf7f05730a1625f38c7d869 | 38 | Apache-2.0 | modules/forked/avatax-calc-rest-php/ |
| https://github.com/TRTT-VOYAGE/Casper | https://github.com/jwasham/Casper | master | 27270d3de3de2e4e6f6c3a706831a6e9dec6a368 | 21 | MIT | modules/forked/casper-ghost-theme/ |

## Totals and controls

- Source files copied: 204
- Per-module migration records: 5
- Batch record: 1
- Expected changed files: 210
- Open source PRs at migration check: none for the five selected source repositories.
- License and copyright notices are retained in each module.
- MIT and Apache-2.0 reuse is subject to their notice, attribution, patent, and other terms.
- Fork source URLs, upstream parent URLs, source branch, source commit, and source tree are recorded in each module's migration record.
- No source repository was deleted, archived, renamed, or modified.
- No source Git history transplant was performed.
- No module is claimed to be a production-ready SaaS product. SaaS readiness, third-party terms, credentials, security, and tests require separate work.
- No destination tests or full security audit were run as part of this snapshot operation.
- Nested workflow files remain archived within module folders and are not activated as destination workflows.
- This PR is for owner review; do not merge without explicit owner approval.

## Integrity note

The destination branch was built from the verified destination main commit after Batch PR #6 was merged. The five source default-branch trees were enumerated without truncation. Destination read-back and final diff verification are pending.
