# TRTT Voyage — Travel Booking & Affiliate Partner Hub

**Project:** DR-TRTT-OPS-001  
**Website:** https://trttvoyage.com  
**Partner marker:** `787950` · **Tracking parameter:** `trs=606759`

A free, static, mobile-first partner directory for TRTT Voyage. It helps visitors discover the Owner-supplied travel partners and continue on the provider's own website.

## Current MVP

- Search and filter 40 active partner placements across flights, transfers, mobility/rentals, eSIM/connectivity, experiences, flight support and luggage storage.
- Preserve the exact Owner-supplied short URLs and supplied full tracking URLs in `data/partners.json`.
- Use the supplied short link as the outbound destination; do not rewrite or append parameters.
- Display a clear affiliate disclosure.
- Open external links with `rel="sponsored nofollow noopener noreferrer"`, safe new-tab behavior and a restrictive referrer policy.
- No cookies, analytics, local storage, user accounts, backend, paid service or external JavaScript dependency.
- GitHub Actions validates catalog integrity and core source requirements on pushes and pull requests.

## Source and link integrity

The source register is recorded in the Command Center repository at `Diamond King/affiliate-links/travelpayouts-787950-2026-11-27.md` and was recovered from merged PR #41.

- Source inventory: 43 supplied entries.
- Active public directory: 40 entries.
- GigSky main/iOS/Android entries are excluded from the active directory under the later Owner direction; the historical source register is preserved unchanged.
- Every short link is stored verbatim. Where a full `tp.media` tracking URL was supplied, it is stored verbatim too.
- URL storage does not prove that a redirect resolves, a campaign is active, marker attribution works, or a commission will be earned. Those checks remain **NOT VERIFIED**.
- The latest 43-entry register does not contain an Owner-supplied hotel partner URL. Hotel offers are intentionally withheld rather than populated with stale or guessed links.

## Run locally

Requires Node.js 20+ (no npm packages are required).

```bash
npm test
```

For a local static preview, serve this directory with any static file server. Do not open `index.html` as a `file://` URL because the browser fetches `data/partners.json`.

## Hosting

This repository is prepared as a static site and can be hosted on GitHub Pages at no hosting cost, subject to GitHub's current plan and repository settings. Pages has **not** been enabled or deployed by this change. A production URL is therefore **NOT VERIFIED**.

## What this is — and is not

This MVP is a partner discovery and outbound referral hub. It is **not** a flight/hotel search engine, live booking engine, reservation system or provider API integration. It does not show live fares, schedules, availability, conversion events or commissions. Visitors complete any booking on the provider's site and must review that provider's terms.

See [Product Scope & Integration Roadmap](docs/PRODUCT-SCOPE.md), [Privacy](PRIVACY.md) and [Security](SECURITY.md).

---
TRTT Voyage · ONE TEAM. ONE VISION. ONE JOURNEY.


## Diamond King connected project bridge

Travelpayout is the travel partner module in DR-TRTT-OPS-001, coordinated by [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6). The connected [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey) owns its separate learning and idea records. See [the bridge guide](docs/DIAMOND-KING-BRIDGE-001.md) for shared record fields, data ownership and synchronization boundaries.


The connected [Amazon Picks hub](https://github.com/TRTT-VOYAGE/AMAZON) is a separate six-item catalog; it retains its own approved product allowlist and affiliate disclosure. See the [Diamond King bridge guide](docs/DIAMOND-KING-BRIDGE-001.md).
