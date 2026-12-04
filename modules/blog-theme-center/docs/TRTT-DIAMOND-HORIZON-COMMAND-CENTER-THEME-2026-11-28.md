# TRTT Voyage — Command Center Diamond Horizon Theme Application

- Project: DR-TRTT-OPS-001
- Repository: TRTT-VOYAGE/TRTTVOYAG-BLOG
- Canonical theme: `blogger/theme/TRTT-Voyage-Diamond-Horizon.xml`
- Design source: `TRTT-VOYAGE/Cocvghuj-trtt-news-bot/TRTT-Voyage-Generation-2-ULTIMATE.xml`
- Source PR: [#141](https://github.com/TRTT-VOYAGE/Cocvghuj-trtt-news-bot/pull/141)
- Source merge commit: `289416b757a5fc6e3b9f7c6c6ab8b06171d7970b`
- Previous package theme preserved at: `blogger/theme/archive/TRTT-Voyage-Diamond-Horizon-before-command-center-20261128.xml`
- Original Diamond Horizon source preserved at: `blogger/theme/reference/TRTT-Voyage-Generation-2-ULTIMATE-source.xml`

## Source distinction
The Command Center backup at `Diamond King/backups/blogger/theme-backup-2026-11-27.xml` is the old Way2Themes Mitti Free Version rollback source. It is not the Diamond Horizon design and is not used as the new active theme.

The actual Diamond Horizon design source is the separate original theme candidate merged in Cocvghuj-trtt-news-bot PR #141. Its reduced Blog1 loop was not copied. This package retains its hardened Blogger Blog1 structure and all 20 existing widget IDs.

## Applied design
- Approved palette: Pink `#E98BAF`, Piyaji `#B77991`, Kathali `#D6A542`, Royal Midnight `#11152D`, White `#FFFFFF`; restrained Cyan `#67E8F9` and Diamond Gold `#FFD700`.
- 1180px editorial width, responsive mobile-first layout and six-item navigation: Home, News, Travel, AI, Tools, About.
- Menu destinations reconciled with `blog-control.json`: News `/search/label/TRTT%20News24BD`; Travel `/search?q=travel`; AI `/search/label/AI`; Tools uses the recorded TRTT tool URL.
- Four homepage discovery cards are limited to News, Travel, AI and Tools.
- Travel Booking and Amazon Picks remain separate homepage actions and standalone pages, not extra top-level navigation items.
- Persistent Dark/Light preference with system-theme default, keyboard-operable button, `aria-pressed`, and guarded localStorage access.
- Diary, My dairy and THINKING ROOM labels are filtered from homepage post cards only. Their post and label routes are not deleted or redirected.
- Legacy `TRTT News24BD` label chips are hidden from post metadata; underlying labels remain unchanged.
- PageList1 and Profile1 are hidden without deleting their widgets. ReportAbuse1 remains present.
- Footer links include prepared About, Privacy, Disclaimer, Affiliate Disclosure and Contact pages plus verified public website, WhatsApp Channel, Telegram Channel and Buy Me a Coffee. No personal WhatsApp number, personal LinkedIn profile or guessed Pinterest URL is included.
- Existing complete Blog1 post/comment/comment-form/pagination/feed/status/next-previous/metadata includables and all 20 widget IDs are preserved.

## Preservation and scope
- Previous package theme and original Diamond Horizon source are archived additively.
- Command Center Mitti backup untouched.
- Seven existing Blogger static page source files and affiliate catalogs are unchanged.
- No existing Blogger posts/pages/layout/widgets are deleted or rewritten.
- No redirect, auto-publish, secret, personal contact detail, third-party CSS/JS library or tracking script is introduced.

## Not tested
Blogger proprietary compiler/import, Layout editor, static-page installation, live page/menu route resolution, real comments/pagination, browser/device/screen-reader/cross-browser behavior, live affiliate redirect/attribution, Blogger API access and production deployment. GitHub CI is not a substitute for these runtime checks.

## Release gate
Export the current live Blogger theme and record existing widgets, layout placements, menu settings, page URLs and comments/pagination behavior before import. Import only after separate Owner approval.
