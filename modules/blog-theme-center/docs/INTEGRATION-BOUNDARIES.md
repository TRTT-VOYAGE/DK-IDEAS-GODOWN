# Integration Boundaries and Source Provenance

## Travelpayout
Source: TRTT-VOYAGE/Travelpayout main data/partners.json and Command Center register Diamond King/affiliate-links/travelpayouts-787950-2026-11-27.md.
43 source entries; 40 active links; 3 GigSky entries excluded per later Owner direction. Exact active short URLs reconciled. Marker 787950 and trs=606759 preserved where supplied. No hotel URL exists in the source register. Redirects, campaign validity, program status and attribution remain NOT VERIFIED.

## Amazon
Source: TRTT-VOYAGE/AMAZON main data/products.json and Command Center register Diamond King/affiliate-links/amazon-2026-11-27.md.
Exactly six Owner-supplied names and URLs reconciled. Product identity, marketplace, redirects, prices, availability and commission attribution remain NOT VERIFIED.

## Blogger
Target: TRTT-VOYAGE/TRTTVOYAG-BLOG. Expected Blogger source host trttvoyage.blogspot.com; verify in Blogger account before API use. Official website https://www.trttvoyage.com/.
Theme candidate was sourced from the original Diamond Horizon theme branch, not the old Mitti backup. Live Blogger theme, Layout, static pages and current post count were not read or modified. The previous 111-post count is historical context; recheck before theme import.

## Functional boundary
Travel Booking and Amazon Picks are static outbound referral directories. No live flight/hotel search, inventory, price feed, checkout, payment, provider API, commission dashboard, click tracking, cookie, analytics or user account is implemented.
Blogger DRAFT automation is optional and requires the four named Blogger secrets. Missing secrets cause a safe skip. It creates DRAFTS only and reads them back; it never publishes or sends Telegram.
GitHub branch/PR status does not prove Blogger import, page installation or production deployment.


# Integration Boundaries and Source Provenance

## Travelpayout
Source: TRTT-VOYAGE/Travelpayout main data/partners.json and Command Center register Diamond King/affiliate-links/travelpayouts-787950-2026-11-27.md.
43 source entries; 40 active links; 3 GigSky entries excluded per later Owner direction. Exact active short URLs reconciled. Marker 787950 and trs=606759 preserved where supplied. No hotel URL exists in the source register. Redirects, campaign validity, program status and attribution remain NOT VERIFIED.

## Amazon
Source: TRTT-VOYAGE/AMAZON main data/products.json and Command Center register Diamond King/affiliate-links/amazon-2026-11-27.md.
Exactly six Owner-supplied names and URLs reconciled. Product identity, marketplace, redirects, prices, availability and commission attribution remain NOT VERIFIED.

## Blogger
Target: TRTT-VOYAGE/TRTTVOYAG-BLOG. Expected Blogger source host trttvoyage.blogspot.com; verify in Blogger account before API use. Official website https://www.trttvoyage.com/.
Theme candidate was sourced from the original Diamond Horizon theme branch, not the old Mitti backup. Live Blogger theme, Layout, static pages and current post count were not read or modified. The previous 111-post count is historical context; recheck before theme import.
The current theme package is frozen for Owner's first live import. The 2–3 new news articles mentioned by Owner must remain intact; their exact titles/content have not been independently inventoried in this source-only stage.

## GitLab
Existing private project: `trttnews24bd-group/Cocvghuj-trtt-news-bot` (project ID 88270725). The new Blogger package is isolated under `integrations/trttvoyag-blog/` on branch `feature/trtt-blog-github-gitlab-bridge-20261128`; GitLab MR !31 is open for Owner review. The initial snapshot is sourced from GitHub commit `5a9d682026381dcbd23822150f27e0a5beaa4059`. The GitHub Actions sync uses secret `GITLAB_TOKEN`; presence and scope are NOT VERIFIED. No GitLab root theme, root pages, root workflows or default branch files were changed.

## Functional boundary
Travel Booking and Amazon Picks are static outbound referral directories. No live flight/hotel search, inventory, price feed, checkout, payment, provider API, commission dashboard, click tracking, cookie, analytics or user account is implemented.
Blogger DRAFT automation is optional and requires the four named Blogger secrets. Missing secrets cause a safe skip. It creates DRAFTS only and reads them back; it never publishes or sends Telegram.
GitHub/GitLab mirror status does not prove Blogger import, page installation or production deployment.
