# TRTT Voyage Blog — 100-Part Quality Roadmap

**Project:** DR-TRTT-OPS-001  
**Scope:** Post-live improvement plan for the existing TRTT Blogger page  
**Status:** Planning only — 100 work units are defined; none of these improvements is authorized for live execution yet.  
**Current theme:** Frozen for the Owner's first live installation. Do not redesign, replace or alter this package until the Owner supplies the next theme.  
**News preservation:** The 2–3 new news articles mentioned by the Owner are protected content. Do not rewrite, delete, re-date, re-label or republish them as part of theme work. First inventory their exact titles and URLs from the live Blogger account after Owner enables access.

## Operating rules
- One unit at a time; each unit has its own branch/PR, evidence and acceptance check where source changes are required.
- No direct commits to GitHub/GitLab main; no silent overwrites.
- GitHub is the source of truth; GitLab is a one-way mirror.
- Existing posts, pages, labels, comments, widgets, affiliate links and settings are preserved unless the Owner explicitly authorizes a change.
- Public content remains English; facts, dates, prices and links require sources.
- No paid APIs, trials, paid fallback, secret exposure or guessed credentials.
- No live Blogger import, publication, Telegram delivery, DNS/security change or production deployment without the required Owner approval.
- Gemini is an optional second-opinion reviewer for public, non-sensitive artifacts only. Access/connector/API is NOT VERIFIED; no key is assumed. The Owner remains the final decision-maker.

## Phase 1 — Source baseline and governance (Parts 01–10)
1. Record the exact live Blogger URL and canonical domain after Owner confirms the live target.
2. Export and archive the current live Blogger XML before any theme operation.
3. Inventory the live Blogger theme widgets and widget IDs.
4. Inventory Layout placements and their order without moving anything.
5. Inventory all current static pages and their public URLs.
6. Inventory the 2–3 new news articles by exact title, URL, publish date and label.
7. Record existing posts, labels, comments and pagination behavior as a baseline.
8. Compare the live theme to the approved GitHub Diamond Horizon source and list differences.
9. Verify the GitHub PR #3 merge state and the GitLab MR !31 merge state.
10. Verify the first GitHub→GitLab sync run and record commit SHAs on both services.

## Phase 2 — Blogger staging and theme installation readiness (Parts 11–20)
11. Confirm the Blogger account's target blog ID without exposing credentials.
12. Confirm the exact blog hostname and custom-domain status from Blogger.
13. Check the Blogger theme XML with a local XML parser.
14. Compare all 20 expected widget IDs against the exported live theme.
15. Generate a rollback checklist referencing the archived live XML.
16. Prepare a staging-only import checklist using the approved Diamond Horizon source.
17. Confirm all seven static-page source slugs against Blogger's current pages.
18. Confirm the News and Travel menu routes against live Blogger routes.
19. Confirm the Blogger comment, pagination and feed settings before import.
20. Present the installation readiness evidence; Owner performs or explicitly authorizes the live import.

## Phase 3 — Homepage structure and navigation (Parts 21–30)
21. Review the live homepage above-the-fold layout on desktop.
22. Review the live homepage above-the-fold layout on mobile.
23. Verify the six top-level navigation labels and their order.
24. Verify News route behavior and its intended label results.
25. Verify Travel route behavior and its intended search results.
26. Verify AI route behavior and its label taxonomy.
27. Verify Tools route and confirm the external destination is still valid.
28. Verify the four homepage discovery cards and their destinations.
29. Verify Travel Booking and Amazon Picks hero actions and standalone pages.
30. Review the footer's policy links and verified public brand channels.

## Phase 4 — News and editorial quality (Parts 31–40)
31. Preserve and source-audit the 2–3 new news articles without changing their published content.
32. Check each article's title, canonical URL, publication date and update date.
33. Verify the primary source for each factual news claim.
34. Check each article's image source, HTTPS URL, alt text and reuse rights.
35. Check article heading hierarchy and readable paragraph structure.
36. Check that each article has no fabricated quote, price, route or statistic.
37. Check the article's News label and archive visibility.
38. Check the article's social preview title, description and image metadata.
39. Check internal links from the homepage and relevant related articles.
40. Produce an editorial quality report with PASS/FAIL/NOT TESTED evidence.

## Phase 5 — Travel content and booking directory (Parts 41–50)
41. Audit the Travel landing page for clarity and current scope.
42. Verify the Travel Booking page slug and public route.
43. Verify the 40 active Travelpayout source entries against the authoritative register.
44. Confirm the three excluded GigSky entries remain excluded.
45. Check every outbound Travelpayout link for exact character preservation.
46. Check the affiliate disclosure placement near Travelpayout links.
47. Check the distinction between referral links and live booking/search functionality.
48. Review destination pages for source dates and factual accuracy.
49. Review travel safety and official-source disclaimers.
50. Publish a Travel section audit report; do not claim redirect/commission verification without provider evidence.

## Phase 6 — Amazon Picks and affiliate trust (Parts 51–60)
51. Verify the six Amazon items against the authoritative Owner allowlist.
52. Check every Amazon short URL for exact preservation.
53. Confirm no unapproved product has entered the catalog.
54. Check product names for consistency without inventing product specifications.
55. Check that no unverified prices, ratings, stock or review counts are shown.
56. Check the Amazon disclosure before the outbound catalog links.
57. Check rel attributes on all affiliate links.
58. Check outbound links open safely without leaking referrer data.
59. Review affiliate page copy for transparent commission language.
60. Produce an affiliate compliance report; commissions and attribution remain NOT VERIFIED without account evidence.

## Phase 7 — SEO and discoverability (Parts 61–70)
61. Verify the canonical URL on homepage and post pages.
62. Verify title and meta-description uniqueness on the homepage.
63. Verify title and meta-description quality on the seven static pages.
64. Verify structured data against the actual Blogger-rendered output.
65. Verify sitemap availability and current URL coverage.
66. Verify robots directives do not block public content unintentionally.
67. Check internal link depth for the new news articles.
68. Check image dimensions, alt text and loading attributes.
69. Review Search Console indexing and performance reports when Owner-connected data is available.
70. Create a prioritized SEO issue list with source evidence; do not fabricate rankings or traffic.

## Phase 8 — Accessibility, mobile and performance (Parts 71–80)
71. Test keyboard navigation through the header and menu.
72. Test keyboard access to the Dark/Light theme control.
73. Test visible focus states on all interactive elements.
74. Check contrast for approved brand colors in both themes.
75. Test responsive layout at narrow mobile width.
76. Test responsive layout at tablet width.
77. Test responsive layout at desktop width.
78. Check image loading and layout shift on a real browser.
79. Run PageSpeed/Lighthouse on the live page and save mobile/desktop evidence.
80. Fix only confirmed defects in isolated, reviewable changes.

## Phase 9 — Reliability, privacy and automation (Parts 81–90)
81. Verify that the GitHub→GitLab workflow uses only the named GitLab token secret.
82. Verify the mirror workflow writes only to the dedicated GitLab branch.
83. Verify the mirror workflow cannot execute Blogger draft or publish jobs.
84. Verify the GitLab mirror's source SHA and file inventory match GitHub.
85. Verify no personal WhatsApp number or personal LinkedIn URL appears in the footer.
86. Verify no secrets, OAuth values, cookies or private account data appear in source.
87. Verify the optional Blogger workflow creates DRAFTS only and reads back the result.
88. Verify draft duplicate protection using a harmless test fixture, not a live publish.
89. Evaluate Gemini as an optional second reviewer using only public, non-sensitive source files and a free access path; if unavailable, record NOT TESTED.
90. Produce a security/privacy/automation evidence report and list all unresolved controls.

## Phase 10 — Release, monitoring and next-theme adaptation (Parts 91–100)
91. Build a full regression checklist covering homepage, news, pages, affiliate links and comments.
92. Run source validation and all repository unit tests.
93. Run browser-based checks on the live Blogger output after Owner installation.
94. Run mobile and tablet checks on the live Blogger output.
95. Verify comments, pagination, feed links and post metadata on live Blogger.
96. Verify the two repository branches and latest mirror commits after sync.
97. Create a launch report with separate PASS, FAIL, NOT TESTED and NOT VERIFIED statuses.
98. Obtain Owner approval for any required live corrections; do not publish or deploy autonomously.
99. When the Owner supplies the next theme, map its sections, CSS, widgets and article layout to the existing Blogger package while preserving the 2–3 news articles and existing posts.
100. Run the new-theme compatibility and regression checks, deliver the adapted Blogger XML and rollback instructions, then wait for Owner approval before live import.

## 30-minute next-theme adaptation target
The Owner's next theme will be treated as a new input artifact. After it is supplied, the first pass will aim to map the current page structure and the 2–3 new news articles into a Blogger-compatible theme within 30 minutes **when the source is compatible and complete**. XML/Blogger compiler validation, responsive QA, widget reconciliation and final corrections may take longer. No fixed completion time is guaranteed before the new theme is inspected.

## Definition of 100% complete
All 100 units must have evidence, but NOT TESTED items cannot be marked PASS. The roadmap is complete only when all required units are either PASS or explicitly waived by the Owner, no unresolved critical defect remains, the live theme/page routes are verified, and the final Blogger rollback package is preserved. A source-only CI pass is not equivalent to a live-ready blog.
