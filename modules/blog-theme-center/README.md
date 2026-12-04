# TRTT Voyage — Blogger Publishing Package

> **Original Owner request (preserved):** "Make is ready for blog. Do all, follow the rules.no bug, use new teavelpayout and amazon link etc. Took your time, i need it hunders"

**Brand:** TRTT Voyage — From Vision to Global Brand! Explore Beyond. Discover Everything.  
**Motto:** ONE TEAM. ONE VISION. ONE JOURNEY.  
**Official website:** https://www.trttvoyage.com/

This repository is the Blogger-ready source package for the TRTT Voyage publication. It contains an original Diamond Horizon theme candidate, copy-ready Blogger static pages, reconciled Travelpayout and Amazon affiliate catalogs, offline validation, and an optional Blogger API workflow that can create verified DRAFTS only.

## Included

| Area | Source | Purpose |
|---|---|---|
| Blogger theme | blogger/theme/TRTT-Voyage-Diamond-Horizon.xml | Original TRTT Diamond Horizon template candidate |
| Static pages | blogger/pages/ | Travel Booking, Amazon Picks, About, Privacy, Disclaimer, Affiliate Disclosure and Contact |
| Travel partner data | data/travelpayout-partners.json | 40 active Owner-supplied Travelpayout placements |
| Amazon data | data/amazon-picks.json | Exactly six Owner-approved Amazon items |
| Draft validation | scripts/create_blogger_html_draft.py | Validates article HTML and optionally creates a Blogger DRAFT |
| Package validation | scripts/validate_blog_package.py | Offline checks for theme, pages, links and privacy boundaries |
| Tests | tests/ | Dependency-free regression tests |
| CI | .github/workflows/validate.yml | Runs package validation on PRs and main pushes |

## Command Center-approved Diamond Horizon navigation

The top navigation follows the six-item Command Center menu: Home, News, Travel, AI, Tools and About.

The homepage has four discovery cards (News, Travel, AI and Tools). Travel Booking and Amazon Picks are separate hero actions and standalone pages, not extra top-level menu items. News and Travel routes match the approved `blog-control.json` source: `/search/label/TRTT%20News24BD` and `/search?q=travel`.

The theme includes a keyboard-accessible Dark/Light switch with a saved browser preference, filters Diary / My dairy / THINKING ROOM posts from the homepage only, suppresses the legacy TRTT News24BD label chip without changing stored labels, and hides PageList1/Profile1 without deleting their widgets. The footer links to the seven prepared Blogger pages and only verified public TRTT Voyage channels. Pinterest is omitted because no verified public brand URL was supplied.

Theme page paths: /p/amazon-picks.html, /p/travel-booking.html, /p/about-us.html, /p/privacy-policy.html, /p/disclaimer.html, /p/affiliate-disclosure.html and /p/contact-us.html. Create the Blogger static pages with matching slugs, then confirm final URLs in Blogger before installing the theme. The menu does not create pages automatically.

## Affiliate catalogs

### Travelpayout
- 43 Owner-supplied source entries were reconciled.
- 40 active placements are included.
- 3 GigSky placements are excluded from the active page, following the later Owner direction.
- Exact supplied short URLs and full tracking URLs are retained in the JSON source data.
- Marker 787950 and tracking parameter trs=606759 are retained where supplied.
- No hotel partner URL was present in the source register, so no hotel card is invented.
- Redirect destinations, campaign validity, marker attribution, current program status, availability and commissions remain NOT VERIFIED.

### Amazon
Exactly six Owner-supplied items are included. Names and short URLs are preserved. No prices, ratings, product images, stock claims or product specifications are invented. The label "Unknown books" remains as supplied.

### Public-page behavior
Affiliate links use rel="sponsored nofollow noopener noreferrer" and open in a new tab. Disclosures appear near the catalogs. Visitors complete transactions on the third-party provider's own site.

This package is an outbound referral directory. It does not provide live fare search, hotel inventory, booking checkout, payment processing, conversion analytics or commission reporting.

## Theme design and preservation
- Original TRTT Diamond Horizon theme source; not the old Mitti/Way2Themes backup.
- Palette: #E98BAF, #B77991, #D6A542, #11152D, #FFFFFF, with restrained #67E8F9 and #FFD700 accents.
- Mobile-first, responsive, system fonts, no external CSS/JavaScript library.
- Preserves 20 observed Blogger widget IDs.
- Includes a complete Blog1 widget path for posts, comments, comment form, pagination, feed links, status messages, next/previous navigation and post metadata JSON; unused ad, Disqus and social-share includes are removed.
- Thinking Room and personal diary content remain separate.
- Footer contains only the verified public WhatsApp Channel, Telegram Channel and Buy Me a Coffee links. No personal WhatsApp number, personal LinkedIn profile or unverified Pinterest URL is included.
- No redirect, auto-publish, delete behavior, eval(), location.href or secret values.

## Local validation
Python 3.12 or later; standard library only:
- python scripts/validate_blog_package.py
- python -m unittest discover -s tests -v

The Blogger API client is installed only by the optional draft workflow when the required secrets are configured.

## Blogger DRAFT workflow
When an Owner-merged change adds an HTML article under blog/drafts/*.html, the workflow checks whether these exact GitHub Actions secrets are configured:
- BLOGGER_BLOG_ID — TRTT Voyage blog only
- BLOGGER_CLIENT_ID
- BLOGGER_CLIENT_SECRET
- BLOGGER_REFRESH_TOKEN

If any are missing, draft creation is skipped and reported; no post is created. If all are configured, the script validates the article, checks for duplicate titles, creates with isDraft=True, and reads the post back to verify ID, title, exact content and DRAFT status. It never publishes and never sends Telegram messages.

Each article must include exactly one H1, at least six H2 sections (five main sections plus FAQ), marker 787950, https://trttvoyage.com, at least one real HTTPS image with descriptive alt text, affiliate disclosure when relevant, safe HTML and HTTPS links. Placeholder images are rejected.

## Release boundaries
- This repository does not directly change Blogger Theme, Layout, page settings or existing posts.
- Do not replace the live theme until the Owner has exported the current Blogger XML and recorded the existing widget/layout configuration.
- Preserve all existing Blogger posts and pages; 111 was an earlier Owner-provided inventory figure, not a current verified count.
- Blogger theme import, static-page installation, live publication, DNS and production routing remain explicit Owner-approved actions.
- Do not claim Blogger API access or secret availability until a real workflow run verifies it.
- GitHub Pages/Vercel deployment is not configured by this repository.

See docs/RELEASE-CHECKLIST.md, docs/INTEGRATION-BOUNDARIES.md, docs/BUILD-LOG.md and docs/TRTT-DIAMOND-HORIZON-COMMAND-CENTER-THEME-2026-11-28.md.

**TRTT Voyage — ONE TEAM. ONE VISION. ONE JOURNEY.**


## Diamond King multi-repository bridge

This Blogger module is connected to the TRTT Voyage project through manual, version-controlled references. The Command Center remains the canonical memory and governance hub. The authoritative affiliate source catalogs remain in their own repositories.

- [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6)
- [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey)
- [Travelpayout](https://github.com/TRTT-VOYAGE/Travelpayout)
- [Amazon Picks](https://github.com/TRTT-VOYAGE/AMAZON)
- [Bridge specification](docs/DIAMOND-KING-BRIDGE-001.md)

The initial GitLab snapshot is a manually reviewed source copy. A one-way GitHub→GitLab Actions workflow is configured for GitHub main pushes, but automatic sync is NOT VERIFIED until the GITLAB_TOKEN secret and a successful workflow run are confirmed. This does not synchronize ChatGPT Memory.


## GitHub ↔ GitLab Blogger source bridge

GitHub is the authoritative source. The current reviewed Blogger package snapshot is mirrored into the existing private GitLab project at `integrations/trttvoyag-blog/`.

- GitHub source: [TRTTVOYAG-BLOG](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG)
- GitHub theme package PR: [#3](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG/pull/3)
- GitLab destination: [TRTT voyage](https://gitlab.com/trttnews24bd-group/Cocvghuj-trtt-news-bot)
- GitLab snapshot MR: [!31](https://gitlab.com/trttnews24bd-group/Cocvghuj-trtt-news-bot/-/merge_requests/31)
- GitLab branch: `feature/trtt-blog-github-gitlab-bridge-20261128`
- Mirror folder: `integrations/trttvoyag-blog/`

The initial source snapshot is copied from GitHub commit `5a9d682026381dcbd23822150f27e0a5beaa4059`. GitHub remains the sole active source of truth; GitLab is an optional one-way backup/review mirror, never a competing edit source. Per the Owner's 2026-11-29 operating policy, GitLab backup is deferred for 3–7 days and only runs when explicitly triggered. The GitHub Actions sync workflow is therefore `workflow_dispatch` only: no automatic push trigger and no scheduled sync. It writes only the dedicated mirror branch/path if manually invoked and the required credential is available. The latest post-merge workflow invocation checked credential availability and skipped the actual mirror step; no GitLab write or backup was performed. No token value is stored in this repository.

The mirror workflow does not run Blogger draft/publish scripts, does not update GitLab `main` directly and does not publish Blogger content. Owner reviews and merges the GitLab MR. See [bridge operations](docs/DIAMOND-KING-BRIDGE-001.md).

## 100-part improvement roadmap

The current Diamond Horizon package is frozen for the Owner's first live installation. The 100-unit roadmap is planning only; no redesign, rewrite of the 2–3 new news articles, or Blogger live mutation is included. [Open the roadmap](docs/100-PART-TRTT-BLOG-QUALITY-ROADMAP-001.md).
