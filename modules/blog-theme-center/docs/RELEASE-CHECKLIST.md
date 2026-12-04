# Blogger Release Checklist — TRTT Voyage

## Before any theme import
- [ ] Owner reviews and merges the package PR.
- [ ] Export/download the current live Blogger theme XML.
- [ ] Record existing widget IDs, layout placements, menu settings, page URLs and comments/pagination behavior.
- [ ] Recheck current post count; 111 is an earlier Owner-provided inventory figure, not a current verified count.
- [ ] Compare the new XML against the 20 observed widget IDs.
- [ ] Import only after separate Owner approval.
- [ ] Inspect Blogger Layout, comments, pagination, labels, search pages, mobile and desktop rendering.
- [ ] Keep the pre-import XML available for rollback.

## Static pages
Create these pages in Blogger from blogger/pages/ and verify their actual slugs:
about-us, privacy-policy, disclaimer, affiliate-disclosure, contact-us, travel-booking, amazon-picks.
The theme expects /p/<slug>.html. A GitHub commit does not create Blogger pages.

## Blogger DRAFT workflow
- [ ] Confirm the four exact Blogger secrets are configured without displaying values.
- [ ] Confirm BLOGGER_BLOG_ID points only to TRTT Voyage.
- [ ] Add reviewed English HTML under blog/drafts/ with a real HTTPS image and source references.
- [ ] Verify the workflow creates a DRAFT and reads back ID/title/content/status.
- [ ] Owner separately approves any live publication.

## Post-publication
Telegram forwarding is separate and requires an explicit trigger after the post is confirmed LIVE. Record actual publication/delivery evidence in Command Center memory and HTML trace.

No DNS change, production deployment, direct theme import, live publication, Telegram message, payment/checkout or unverified affiliate claim is included in this repository task.


## Diamond Horizon Command Center theme preview
- [ ] Review six top-level links: Home, News, Travel, AI, Tools, About.
- [ ] Verify four homepage discovery cards and separate Travel Booking/Amazon Picks hero actions.
- [ ] Verify Dark/Light switch with keyboard, system default, persistence and blocked-storage fallback.
- [ ] Confirm Diary, My dairy and THINKING ROOM posts are absent from homepage cards but their own label/post routes remain accessible.
- [ ] Confirm legacy TRTT News24BD label chips are hidden without modifying post labels.
- [ ] Confirm PageList1/Profile1 are hidden and retained; ReportAbuse1 remains.
- [ ] Confirm all footer page slugs and public links; no personal WhatsApp/LinkedIn or guessed Pinterest URL.
- [ ] Run XML parser, package validator and regression suite.
- [ ] Export current live Blogger XML and record existing layout/widgets/pages before any import.
- [ ] Obtain separate Owner approval before Blogger theme import or page installation.
