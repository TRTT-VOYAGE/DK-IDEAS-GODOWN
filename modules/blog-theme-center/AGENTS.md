# AGENTS.md — TRTT Voyage Blogger Package

Project: DR-TRTT-OPS-001  
Repository: TRTT-VOYAGE/TRTTVOYAG-BLOG  
Brand: TRTT Voyage — From Vision to Global Brand! Explore Beyond. Discover Everything.

## Source of truth and scope
- This repository owns the Blogger theme candidate, static-page source, editorial package validation and the draft-only Blogger workflow.
- Diamond King Command Center remains the canonical project memory/coordination hub.
- Travelpayout and Amazon remain separate source repositories. Their data may be copied here as a versioned publication snapshot; do not alter their source repositories from this project.
- Never mix FlightScoutPro assets, credentials, blog IDs or workflows into TRTT Voyage.

## Required workflow
1. Inspect repository instructions, current branch, files, workflows, issues and open PRs.
2. Work only on a feature branch; never commit directly to main.
3. Preserve existing content and history. Add files or append records; do not silently delete.
4. Read back every changed file from GitHub.
5. Run python scripts/validate_blog_package.py and python -m unittest discover -s tests -v.
6. Use GitHub Actions as additional evidence when the workflow runs.
7. Open or update one PR for the related change batch.
8. Do not merge the PR; Owner review and merge are required.
9. Do not import a Blogger theme or change live Blogger pages/layout without separate Owner approval.

## Affiliate source rules
- Travelpayout: use only the reconciled Owner-supplied register. Keep marker 787950 and trs=606759 exactly where supplied. Current active snapshot: 40 entries; GigSky excluded by Owner direction; no hotel URL was supplied.
- Amazon: exactly six Owner-approved names and exact URLs. Do not add, replace or rewrite links without Owner approval.
- Never fabricate redirect status, provider approval, current prices, availability, commissions or conversions.
- Public affiliate links require clear disclosure and rel="sponsored nofollow noopener noreferrer".

## Content rules
- Public content is English.
- Include https://trttvoyage.com where relevant and marker 787950 in Blogger article drafts.
- Verify facts, dates, prices and source links. Do not invent sources, images, testimonials or product claims.
- Blog articles require one H1, five substantive H2 sections plus FAQ, a real HTTPS image with descriptive alt text, and affiliate disclosure where relevant.
- No placeholder image URLs.
- Do not publish a live post, send a Telegram message or claim delivery without explicit approval and platform confirmation.

## Theme and privacy
- Use TRTT palette: #E98BAF, #B77991, #D6A542, #11152D, #FFFFFF; cyan/gold accents only sparingly.
- Preserve the 20 observed Blogger widget IDs.
- Keep Thinking Room, family/personal experiments and personal diary content out of the public homepage.
- Footer may include only verified public brand links. Exclude personal WhatsApp numbers, personal LinkedIn profiles and guessed URLs.
- Never commit or print tokens, passwords, OAuth credentials, recovery codes or cookies.

## Blogger API workflow
- Exact secret names: BLOGGER_BLOG_ID, BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN.
- Never assume they exist. The workflow skips draft creation if any are absent.
- Blogger writes must use isDraft=True; read back and verify the ID, title, content and DRAFT status.
- Never call Blogger publish APIs from this repository.
- No Telegram integration is part of the draft workflow.

## Append-only project trace
For every substantive project change, append a dated record to docs/BUILD-LOG.md and to the Command Center memory log/HTML trace. Never rewrite historical entries.


## GitHub ↔ GitLab Blogger mirror
- GitHub `TRTT-VOYAGE/TRTTVOYAG-BLOG` is the canonical source.
- The existing private GitLab project `trttnews24bd-group/Cocvghuj-trtt-news-bot` receives this repository under `integrations/trttvoyag-blog/`.
- Use the dedicated branch `feature/trtt-blog-github-gitlab-bridge-20261128`; never write GitLab main directly.
- The sync direction is GitHub → GitLab only. Do not edit the mirror copy in GitLab.
- The sync workflow requires the GitHub Actions secret `GITLAB_TOKEN`; never assume it exists, reveal it or print it. If missing, skip the sync and report NOT VERIFIED.
- The mirror workflow must never execute Blogger draft/publish or Telegram jobs.
- Keep the existing GitLab root site, legacy theme, pipelines and data untouched.

## Current live-theme freeze
- Preserve the current Diamond Horizon theme as-is for the Owner's first live installation.
- Preserve the 2–3 new news articles identified by the Owner; do not rewrite, delete, re-date, re-label or republish them during theme adaptation.
- The next theme is a separate input artifact; inspect it before estimating adaptation time.
- The 100-part roadmap is planning only until the Owner starts each unit.

## Optional Gemini review
- The Owner requested Gemini as an optional second-opinion reviewer.
- Use only a free, authorized access path and public, non-sensitive artifacts.
- No Gemini connector/API key is assumed or verified. Never send secrets, credentials, private Blogger data or personal drafts to a second model.
- Diamond King remains responsible for implementation, validation and evidence; the Owner remains final decision-maker.


## Owner-approved operating policy override — 2026-11-29
- GitHub is the sole active engineering workspace and source of truth for current work.
- GitLab is an optional backup destination after a 3–7 day interval, only when the Owner explicitly triggers a backup. Never sync automatically on push or on a schedule.
- The GitHub Actions GitLab mirror workflow must remain `workflow_dispatch` only. A successful workflow with a skipped mirror step is not evidence of a GitLab backup.
- The Owner authorizes Diamond King to merge GitHub PRs only after checking the exact current head SHA, complete diff, review state, mergeability, required checks and security implications. Never bypass branch protection or failing/pending required checks. This later authorization supersedes the older instruction requiring Owner-only PR merge.
- Keep Blogger theme work as version-controlled GitHub source until a separate live-install trigger; no live Blogger import/publication, Telegram delivery, DNS/security/account changes or production deployment without the applicable approval.
