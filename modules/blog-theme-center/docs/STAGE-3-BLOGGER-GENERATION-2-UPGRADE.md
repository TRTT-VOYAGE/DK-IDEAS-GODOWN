# Stage 3 — TRTT Voyage Blogger Generation 2 Mobile/Search Upgrade

- Project: DR-TRTT-OPS-001
- Source repository: TRTT-VOYAGE/TRTTVOYAG-BLOG
- Baseline theme: `blogger/theme/TRTT-Voyage-Diamond-Horizon.xml`
- New additive candidate: `blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml`

## Purpose
The existing Diamond Horizon package already contains the approved six-item navigation, four homepage discovery cards, outbound Travel Booking and Amazon Picks pages, a dark/light theme switch, and Blogger's full Blog1 post/comment/pagination structure. The new candidate closes two observed usability gaps: there was no visible site-search form and the mobile navigation was only a horizontally scrolling link row, not a keyboard-operable menu control.

## Candidate changes
- Add a visible Blogger-compatible GET search form using `/search?q=...`.
- Add a mobile menu button with `aria-controls`, `aria-expanded`, and an explicit open/close state.
- Keep the existing six top-level links and approved News/Travel routes unchanged.
- Add separate Diary and Thinking Room landing-page source files. These link to posts carrying the respective labels; they do not expose drafts or alter post visibility.
- Keep Travel Booking and Amazon Picks as existing outbound referral directories. No price, rating, stock, fare, hotel inventory, checkout or payment feature is invented.
- Preserve the original theme file and every existing Blogger widget ID and order.

## Files
- `blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml`
- `blogger/pages/diary.html`
- `blogger/pages/thinking-room.html`
- `scripts/validate_theme_upgrade.py`
- `tests/test_theme_upgrade.py`

## Verification boundary
The validator parses the candidate as XML, compares the full Blogger widget ID/order list with the baseline, and checks the search, mobile menu, routes, journal pages, brand identity, approved palette and forbidden-code boundaries. This does not compile the theme in Blogger or prove browser behavior. Actual Blogger import, menu operation on Android/iOS, search result behavior, page installation and screen-reader testing remain NOT TESTED until a preview/live Blogger environment is available.

## Release gate
Export the current live Blogger theme and record widget IDs, layout placements, menu settings, page URLs and comments/pagination behavior before import. The candidate must be reviewed and merged first. Installing the theme or creating live static pages requires separate Owner approval. Existing posts/pages and live theme remain untouched.
