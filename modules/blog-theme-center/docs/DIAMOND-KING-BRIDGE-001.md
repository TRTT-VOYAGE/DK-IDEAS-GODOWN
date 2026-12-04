# Diamond King Bridge — TRTT Voyage Blogger Publishing Module

**Project:** DR-TRTT-OPS-001  
**Module:** blog-publishing  
**Human Owner:** Diamond Raja  
**AI collaborator:** Diamond King (ChatGPT)  
**Status:** Source-level repository connection; no runtime synchronization.

## Connected repositories
- [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6) — canonical project memory, decisions, governance and registry.
- [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey) — Learning Universe, Idea Universe and curated learning artifacts.
- [Travelpayout](https://github.com/TRTT-VOYAGE/Travelpayout) — authoritative Travelpayout partner catalog and outbound referral hub.
- [Amazon Picks](https://github.com/TRTT-VOYAGE/AMAZON) — authoritative six-item Amazon allowlist and referral UI.
- [TRTT Blogger Package](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG) — Blogger theme candidate, static page sources, publication policy and draft-only workflow.

## Source-of-truth boundaries
- This repository owns the Blogger theme candidate, Blogger page source fragments, content standards, draft validator and Blogger DRAFT automation.
- Travelpayout's main branch remains authoritative for partner data. This repo stores a reconciled publication snapshot only.
- AMAZON main remains authoritative for the six approved product names and URLs. This repo stores a publication snapshot only.
- Command Center main remains authoritative for cross-project memory, decisions and project governance.
- Learning Journey main remains authoritative for its learning and idea content.

## Shared record contract
Cross-repository references may identify project code, system ID, record type/ID, title, owner, status, source repository/path/commit, evidence URLs, update time and visibility. Do not copy private chats, secrets, sensitive personal data or unrelated personal content.

## Synchronization and safety
- Bridge mode is manual, version-controlled references and reviewed data snapshots.
- No automatic repository replication, webhook, background agent or ChatGPT Memory↔GitHub synchronization is implemented.
- No raw private ChatGPT conversation is copied into this repository.
- No FlightScoutPro assets, secrets or blog identifiers are used.
- Blogger API credentials are optional GitHub Actions secrets and are never read/displayed by the source validation workflow.
- Blogger API workflow may create only verified DRAFTS. It never publishes and never sends Telegram.
- Live theme import, static page installation, live publication, production deployment, DNS/security changes and account permission changes require separate Owner approval.

## Operational rule
Every substantive task must be recorded append-only in this repository's docs/BUILD-LOG.md and in the Command Center memory log/HTML trace. Preserve previous records.


## Final central bridge merge — 2026-11-28

The Command Center fifth-module bridge PR #112 has merged to main at `6eb0cc4fc0b2445a596e7823a89a026db2d065c5`. The central machine-readable registry now includes TRTTVOYAG-BLOG as module five. This is a manual version-controlled source bridge, not automatic synchronization. Blogger theme import and page installation remain NOT TESTED.


## Diamond Horizon theme memory application — 2026-11-28

The canonical Blogger theme incorporates the Command Center Diamond Horizon design source recorded in Cocvghuj-trtt-news-bot PR #141 (merge commit `289416b757a5fc6e3b9f7c6c6ab8b06171d7970b`). The separate Command Center Mitti backup remains a rollback archive and is not the Diamond Horizon design. The package retains its full Blog1 implementation and all 20 widget IDs; both previous theme variants are archived for traceability. This is a source change only, not a live Blogger import.


# Diamond King Bridge — TRTT Voyage Blogger Publishing Module

**Project:** DR-TRTT-OPS-001  
**Module:** blog-publishing  
**Human Owner:** Diamond Raja  
**AI collaborator:** Diamond King (ChatGPT)  
**Status:** GitHub source + GitLab snapshot MR; one-way sync workflow prepared; credential execution NOT VERIFIED.

## Connected repositories
- [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6) — canonical project memory, decisions, governance and registry.
- [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey) — Learning Universe and Idea Universe.
- [Travelpayout](https://github.com/TRTT-VOYAGE/Travelpayout) — authoritative partner catalog.
- [Amazon Picks](https://github.com/TRTT-VOYAGE/AMAZON) — authoritative six-item Amazon allowlist.
- [TRTT Blogger Package](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG) — Blogger theme candidate, static page sources, content policy and draft-only workflow.
- [GitLab mirror project](https://gitlab.com/trttnews24bd-group/Cocvghuj-trtt-news-bot) — existing private GitLab project; the Blog package is isolated under `integrations/trttvoyag-blog/`.

## Source-of-truth boundaries
- GitHub `TRTT-VOYAGE/TRTTVOYAG-BLOG` is the canonical Blogger source repository.
- GitLab `trttnews24bd-group/Cocvghuj-trtt-news-bot` is a backup/review destination only for the Blog package snapshot. Existing GitLab root site, legacy theme, posts, pipelines and settings remain separate and untouched.
- Travelpayout main remains authoritative for partner data. This Blogger repo stores a publication snapshot only.
- AMAZON main remains authoritative for the six approved product names and URLs. This repo stores a publication snapshot only.
- Command Center main remains authoritative for cross-project memory, decisions and governance.
- Learning Journey main remains authoritative for learning and idea content.

## GitHub → GitLab mirror
- Source branch for the initial snapshot: `feature/trtt-blog-command-center-theme-20261128`.
- Source commit: `5a9d682026381dcbd23822150f27e0a5beaa4059`.
- GitHub review: [Blogger theme PR #3](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG/pull/3).
- GitLab branch: `feature/trtt-blog-github-gitlab-bridge-20261128`.
- GitLab review: [MR !31](https://gitlab.com/trttnews24bd-group/Cocvghuj-trtt-news-bot/-/merge_requests/31).
- Mirror root: `integrations/trttvoyag-blog/`.
- Initial mirror commit: `89f8bb1747b88e78ce6d22e20357d79c376df264`.
- The GitHub Actions workflow `.github/workflows/sync-gitlab-mirror.yml` runs after pushes to GitHub `main` or the active reviewed feature branch. It updates the dedicated GitLab mirror branch, never GitLab `main`.
- Required GitHub Actions secret: `GITLAB_TOKEN`, with GitLab `write_repository` permission. Secret presence and permission scope are NOT VERIFIED by this chat. The workflow fails closed if it is absent; it never prints the value.
- Sync is one-way: GitHub → GitLab. Do not edit the mirror folder in GitLab. Changes must be made in GitHub and mirrored forward.
- The initial snapshot is committed and reviewable. The GitLab MR must be Owner-merged. Automatic subsequent sync is NOT VERIFIED until a GitHub Actions run succeeds using the configured secret.

## Shared record contract
Cross-repository references may identify project code, system ID, record type/ID, title, owner, status, source repository/path/commit, evidence URLs, update time and visibility. Do not copy private chats, secrets, sensitive personal data or unrelated personal content.

## Synchronization and safety
- No bidirectional sync. No GitLab-to-GitHub overwrite.
- The GitLab mirror workflow never executes Blogger API, draft, publish or Telegram tasks.
- The workflow writes only under `integrations/trttvoyag-blog/` on the dedicated feature branch.
- No raw private ChatGPT conversation is copied into the Blog repository.
- No FlightScoutPro assets, credentials or blog identifiers are used.
- Blogger API credentials remain separate optional GitHub Actions secrets and are never exposed by the mirror workflow.
- Blogger API workflow may create only verified DRAFTS. It never publishes and never sends Telegram.
- Live theme import, static page installation, live publication, production deployment, DNS/security changes and account permission changes require separate Owner approval.

## Operational rule
Every substantive task must be recorded append-only in this repository's `docs/BUILD-LOG.md` and in the Command Center memory log/HTML trace. Preserve previous records.

## Next operating sequence
1. Owner reviews and merges GitHub PR #3 to freeze the intended theme package on GitHub main.
2. Owner reviews and merges GitLab MR !31 to establish the private GitLab snapshot.
3. Verify GitHub Actions `GITLAB_TOKEN` configuration and run the first post-merge mirror sync; do not assume the secret exists.
4. Owner imports the theme/pages into Blogger and performs the live check.
5. Start the 100-part post-live quality roadmap one small unit at a time.
6. When the Owner supplies the next theme, map its structure to the existing Blogger package and preserve the 2–3 new news articles. Target a 30-minute first adaptation pass only if the new source is compatible; final validation may take longer.

## Gemini review lane
The Owner has now requested Gemini as an optional second-opinion reviewer. No Gemini connector or API credential is available/verified in this chat. The roadmap reserves a review lane for Gemini using only public, non-sensitive artifacts and a free access path if the Owner enables it. Never send secrets, private Blogger data, unpublished personal content or credentials to a second model. Diamond King remains responsible for implementation, tests and evidence; Owner remains final decision-maker.
