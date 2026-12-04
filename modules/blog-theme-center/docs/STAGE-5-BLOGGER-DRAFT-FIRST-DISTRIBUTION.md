# Stage 5 — Blogger Draft-First Distribution Runbook

**Project:** DR-TRTT-OPS-001  
**Status:** Source package and CI gate; live Blogger API outcome depends on configured GitHub Actions secrets and Owner merge.

## Current pipeline

1. Research a topic using primary sources and record the date checked.
2. Prepare English article HTML under `blog/drafts/`.
3. Include the TRTT Voyage site link and marker `787950`, one properly attributed HTTPS image, one H1, at least six H2 sections (including FAQ), source links and an affiliate disclosure when relevant.
4. Do not include an affiliate URL unless it has passed the separate partner-offer evidence workflow. Owner-supplied affiliate links remain pending until independently verified.
5. The pull-request validation workflow runs the package validator, offline HTML validation for every draft and the unit tests.
6. Owner reviews and merges the PR. The merge to `main` triggers the existing Blogger DRAFT-only workflow for changed `blog/drafts/*.html` files.
7. The workflow checks the presence of the four exact Blogger secrets without printing their values. If any are absent, it skips the API operation and reports that no post was created.
8. If configured, the script inserts with `isDraft=True`, then reads the post back and verifies its ID, title, content and DRAFT status. It never calls a publish endpoint.

## Safety and verification boundaries

- A merged HTML file is not proof of a Blogger post.
- A successful workflow is not enough by itself: require a verified Blogger Post ID and read-back status `DRAFT`.
- No live publish, theme import, static-page installation, payment, analytics collection or Telegram delivery is part of this workflow.
- Telegram is allowed only after a confirmed live post and explicit Owner approval.
- Never print or copy OAuth credentials, refresh tokens or other secrets into files, logs or chat.
- If the Blogger secrets are absent, do not request their values in chat. Report the skip and keep the HTML draft ready.

## Current article candidate

`blog/drafts/2026-11-29-sunuraxi-booking-planning-guide.html`

The article uses current visitor guidance from the Barumini Foundation, quotes no prices, makes no live availability claims, contains no affiliate links and attributes its Wikimedia Commons image. Its source check date is 29 November 2026.

## Manual offline check

```bash
python scripts/create_blogger_html_draft.py --validate-only blog/drafts/2026-11-29-sunuraxi-booking-planning-guide.html
python -m unittest discover -s tests -v
```

This offline validation does not contact Blogger or verify account credentials.
