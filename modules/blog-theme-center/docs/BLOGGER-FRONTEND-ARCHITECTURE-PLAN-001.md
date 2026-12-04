# TRTT Voyage Blogger — Frontend Architecture Plan

- **Project:** DR-TRTT-OPS-001
- **Repository:** `TRTT-VOYAGE/TRTTVOYAG-BLOG`
- **Planning branch:** `feature/trtt-blogger-frontend-architecture-plan-20261128`
- **Status:** Architecture plan only. No live Blogger theme, post, page, layout, setting or account state is changed by this document.
- **Existing theme candidate:** `blogger/theme/TRTT-Voyage-Diamond-Horizon.xml`
- **Theme identity:** Diamond Horizon

## 1. Architecture decision

Blogger's production theme is an XML document with Blogger-specific namespaces, tags, expressions and widget definitions. HTML defines the page structure inside that XML; CSS is primarily maintained in the theme's `b:skin`; JavaScript is included in guarded script blocks in the theme. A conventional standalone `index.html`, `style.css`, `script.js` bundle is not the Blogger installation format.

The current Diamond Horizon XML is the canonical theme candidate for this repository. This plan organizes and audits that implementation; it does not authorize a redesign or replacement. Keep the existing source and all observed widget IDs intact. Do not copy a reduced Blog1 loop or replace Blogger's native post/comment/pagination behavior with a custom static renderer.

## 2. Brand and visual system

Use only the approved TRTT palette:
- Pink: `#E98BAF`
- Piyaji: `#B77991`
- Kathali: `#D6A542`
- Royal Midnight: `#11152D`
- White: `#FFFFFF`
- Restrained accents only: Cyan `#67E8F9`, Diamond Gold `#FFD700`

Visual direction: editorial travel publication, strong readable typography, restrained gold detailing, generous whitespace, clear content hierarchy and fast mobile rendering. Do not introduce unapproved orange, purple, blue, navy variants, sage or ivory colors. Prefer system fonts and CSS already included in the theme; do not add paid fonts, external UI libraries or third-party CSS frameworks.

## 3. HTML / Blogger XML structure

Keep the Blogger XML document as the single installable theme artifact. Organize the structure into these semantic regions without changing the Blogger data model:

1. **Document head:** Blogger `all-head-content`, viewport, theme color, dynamic title, description/canonical/robots metadata where supported, and social preview metadata without duplicating Blogger-generated tags.
2. **Site header:** brand title, tagline and accessible menu toggle.
3. **Primary navigation:** exactly six top-level destinations, in order: Home, News, Travel, AI, Tools, About.
4. **Homepage hero:** TRTT Voyage positioning statement and primary discovery actions.
5. **Discovery cards:** exactly four categories: News, Travel, AI and Tools.
6. **Editorial content region:** native Blogger Blog1 widget for post list, post detail, comments, comment form, pagination, feeds, status messages, next/previous navigation and post metadata.
7. **Sidebar:** existing Blogger widgets only where useful and privacy-safe; do not delete widget definitions merely to hide them.
8. **Footer:** prepared policy/static-page links and verified public TRTT channels only.
9. **Static pages:** keep their source fragments under `blogger/pages/`; create or edit live Blogger pages only through a separately approved installation step.

Travel Booking and Amazon Picks remain separate homepage hero actions / standalone pages, not additional top-level menu items. Thinking Room stays a separate page/module and is not promoted into the public homepage.

### Navigation routes to preserve

- News: `/search/label/TRTT%20News24BD`
- Travel: `/search?q=travel`
- AI: `/search/label/AI`
- Tools: use the already approved Tools destination from the Command Center menu source.
- Home and About: use the current theme's verified routes.

Do not silently alter stored post labels to make navigation work. Verify live route behavior after any separately approved theme installation.

## 4. CSS architecture

Keep the stylesheet in the existing `b:skin` CDATA block unless a later, separately tested asset-hosting design is approved.

Organize CSS in this order:
1. Design tokens and reset/box sizing.
2. Global typography, links, images and focus styles.
3. Site shell, header and primary navigation.
4. Hero and four discovery cards.
5. Main content grid, Blog1 post cards and article typography.
6. Sidebar and widget presentation.
7. Static-page and affiliate-card components.
8. Footer and policy links.
9. Dark/Light theme variables and control states.
10. Responsive breakpoints and reduced-motion preferences.

Requirements:
- Mobile-first, fluid layout; no horizontal page overflow.
- Maintain readable contrast and visible keyboard focus.
- Touch targets should be comfortable on phones.
- Images remain responsive, preserve intrinsic aspect ratio and use descriptive alt text.
- Avoid layout shifts by defining image dimensions/aspect ratios where known.
- Respect `prefers-reduced-motion`; avoid animation that blocks reading.
- Keep selectors scoped and avoid broad rules that unexpectedly break Blogger widgets.
- Do not use inline styles for repeated components when a reusable class is appropriate.

## 5. JavaScript architecture

JavaScript is progressive enhancement, not a dependency for reading posts or navigating core pages. Keep scripts small, vanilla and guarded; no external libraries, tracking beacons, `eval()`, automatic redirects or forced navigation.

Planned responsibilities:
- Accessible mobile navigation toggle with `aria-expanded`, keyboard support and escape-to-close behavior.
- Dark/Light switch with system preference as the initial default, a visible state and safe storage fallback if browser storage is blocked.
- Search control that submits to Blogger's native search route and remains usable without JavaScript.
- Optional small interaction helpers only where they materially improve usability.

Do not introduce a custom post loader, infinite scroll, client-side rewriting of article content or scripts that hide/delete posts. Diary, My dairy and THINKING ROOM labels may remain filtered from homepage cards only, as already specified; their post and label routes must not be deleted or redirected.

## 6. Content and privacy boundaries

- Preserve all existing published posts, dates, labels, comments and static pages.
- Preserve the Owner-identified 2–3 new news articles exactly; inventory their real titles and URLs before any live theme work.
- Keep personal diary, family experiments and Thinking Room material out of public homepage cards.
- Footer links must be verified public brand links; no personal WhatsApp number, personal LinkedIn profile or guessed social URL.
- Affiliate links retain exact Owner-approved URLs and disclosures, with `rel="sponsored nofollow noopener noreferrer"`.
- Do not invent prices, ratings, product images, provider status, commissions or live availability.

## 7. SEO and discoverability

- Keep Blogger's canonical URL behavior and avoid duplicate canonical tags.
- Use one clear page title and description per view where Blogger data is available.
- Preserve semantic heading hierarchy: one primary H1 per page view, then ordered H2/H3 sections.
- Article structured data must reflect actual post data; do not emit fabricated author, date, image or review fields.
- Keep internal links crawlable as normal anchors.
- Do not block public article pages or static pages with accidental robots directives.
- Verify sitemap and Search Console separately; a successful theme build does not prove Google indexing or ranking.

## 8. Performance and accessibility acceptance

The implementation phase must verify:
- No JavaScript or CSS console errors on homepage, label/search page, article page and static page.
- No broken internal links or missing theme assets.
- No horizontal overflow at common mobile widths.
- Navigation, search, theme switch and links are keyboard operable.
- Meaningful alt text, visible focus, accessible labels and adequate contrast.
- Images are not unnecessarily oversized; no placeholder or broken image source.
- Blog1 post display, comments, comment form, pagination, feed links and next/previous links remain native and functional.
- No private/personal content leaks into homepage or footer.

## 9. Validation sequence

Before any implementation PR is considered ready:
1. Parse the theme as XML.
2. Confirm all 20 observed widget IDs remain present and unique.
3. Confirm required Blog1 includables and Blogger widget settings.
4. Run `python scripts/validate_blog_package.py`.
5. Run `python -m unittest discover -s tests -v`.
6. Inspect the complete diff for unintended edits to posts, pages, affiliate data or workflows.
7. Run browser/mobile checks on representative Blogger routes when a safe staging or preview route is available.
8. Record tests and limitations in the append-only build log.

A GitHub CI pass does not prove Blogger's proprietary compiler/import, live Layout behavior, real comments/pagination, live page routes or browser rendering. Those remain NOT TESTED until directly observed.

## 10. Release gates and staged work

| Stage | Work | Gate |
|---|---|---|
| A — Architecture | This document and source map | Owner reviews and merges this planning PR |
| B — Source audit | XML/widget/CSS/JS audit against current candidate | No live Blogger changes |
| C — Implementation | Small, reviewable theme improvements only if needed | Separate PR with tests and diff evidence |
| D — Preview QA | Desktop/mobile, accessibility, routes and Blog1 behavior | Staging/preview evidence |
| E — Live baseline | Export current live XML; inventory widgets, layout, pages, news posts and settings | Owner provides/approves access and baseline |
| F — Installation | Import approved theme and install static pages | Separate explicit Owner approval |
| G — Draft automation | Verify exact Blogger secrets availability; create DRAFT only and read back ID/status | Never publish automatically |

## 11. Explicit non-goals

This plan does not authorize:
- Replacing the current live theme or importing XML into Blogger.
- Deleting, rewriting, re-dating, re-labeling or republishing any existing post.
- Changing Blogger layout, widget placement, page settings, custom domain or DNS.
- Live Blogger publishing or Telegram distribution.
- Introducing paid services, paid APIs, trials, paid fallback, external CSS/JS libraries or unverified integrations.

## 12. Current baseline facts

- Repository main at planning start: `ecf2f46984ec008b3f06e7d3685fc63ffa9a37a2`.
- Blogger article PR #5: CLOSED and MERGED at `ecf2f46984ec008b3f06e7d3685fc63ffa9a37a2`. This is source-code merge evidence only; it is not proof of a Blogger post DRAFT.
- Existing Diamond Horizon XML, seven static-page sources, affiliate catalogs, package validator, regression tests and draft-only workflow already exist.
- Live Blogger import, browser/device rendering, Blogger API secret availability and draft creation are NOT VERIFIED.

**TRTT Voyage — ONE TEAM. ONE VISION. ONE JOURNEY.**
