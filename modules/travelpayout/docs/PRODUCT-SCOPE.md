# Product Scope & Integration Roadmap

**Product:** TRTT Voyage Travel Booking & Affiliate Partner Hub  
**Project:** DR-TRTT-OPS-001  
**Status:** MVP source build; production integration not yet authorized or verified.

## 1. User problem

Travelers need one clear TRTT Voyage entry point to discover trusted travel-service destinations without hunting through scattered links.

## 2. Current vertical slice

1. Open the TRTT Voyage partner hub.
2. Search or filter a provider by service category.
3. Review the affiliate disclosure and partner label.
4. Open the exact Owner-supplied partner URL.
5. Complete any booking directly with the provider.

## 3. Included in MVP

- Static responsive partner directory.
- 40 active placements recovered from the 43-entry Owner register.
- Exact short-link preservation and exact supplied full tracking URL storage.
- Marker metadata `787950` and `trs=606759`.
- Later Owner direction excluding three GigSky placements from the active public catalog; historical register unchanged.
- Affiliate disclosure, privacy/security boundaries, accessibility basics and automated validation.
- No visitor analytics or personal data collection.

## 4. Explicitly not included

- Live flight/hotel search, price quotes, seat/room availability or booking checkout.
- Travelpayouts API, partner widgets, deeplinks generated from user search inputs or provider webhooks.
- User accounts, saved trips, payment processing, customer data or server database.
- Conversion/commission dashboards or revenue claims.
- Live deployment, custom-domain routing, DNS changes or Blogger/Telegram distribution.

The latest Owner-supplied 43-entry register contains no hotel partner URL. Hotel links from older unrelated catalogs are not imported without current confirmation.

## 5. Integration gates

Before a provider API or booking widget is added, obtain and verify its current official documentation, permitted use, rate limits, required attribution, data restrictions and whether a free tier is available. Do not assume a Travelpayouts API key or secret exists. Never place private credentials in client-side JavaScript.

Before commission reporting, use a real provider export or authenticated reporting endpoint and preserve its reporting period, currency, timezone, status definitions and source file. Do not estimate conversions or commissions from clicks.

Before production hosting, verify the GitHub Pages settings, build output, project URL, custom-domain/DNS plan and rollback path. Deployment and DNS changes require Owner approval.

## 6. Acceptance criteria

- [x] 40 active partner records load from versioned JSON.
- [x] Search and category filters work through browser-side JavaScript.
- [x] Each active destination is HTTPS and preserves the exact supplied short URL.
- [x] Supplied full tracking URLs are retained unchanged in source data.
- [x] Three GigSky placements remain excluded from the public directory.
- [x] Affiliate disclosure is visible before the directory.
- [x] External links include sponsored/nofollow/noopener/noreferrer.
- [x] No external runtime dependency, cookie, analytics or local storage.
- [x] Static tests validate the marker, source inventory count, link shape and safety constraints.
- [ ] Provider redirect/campaign/marker attribution independently verified.
- [ ] Current hotel affiliate URL supplied and verified.
- [ ] Provider API/widget integration approved and implemented.
- [ ] Commission/conversion report connected to real source data.
- [ ] Browser/mobile/screen-reader manual QA completed.
- [ ] GitHub Pages enabled and live deployment verified.
- [ ] Production/custom-domain routing approved and tested.
