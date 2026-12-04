# TRTT Voyage — Diamond Horizon Sovereign OS Theme

- Project: DR-TRTT-OPS-001
- Candidate: `blogger/theme/TRTT-Voyage-Diamond-Horizon-Sovereign-OS.xml`
- Base: `blogger/theme/TRTT-Voyage-Diamond-Horizon-Gen2-Mobile-Search.xml`
- Status: GitHub source candidate only; not imported into Blogger.

## Customer-first direction

The homepage is the storefront. On a phone, the first screen identifies TRTT Voyage, DR-DK SOVEREIGN AI OS, Automated GitOps & AI-Driven Workflow, and Headless AI-Powered Content Pipeline. Primary actions lead to the public Sovereign OS and Command Center GitHub repositories. Existing Travel Booking and Amazon Picks actions remain.

## Public activity window

The homepage shows the latest public OS commit, latest public Actions workflow run and open pull-request count in the Command Center. It uses unauthenticated public GitHub REST metadata only, with no credentials. Results are cached in browser localStorage for ten minutes. Each signal has a direct GitHub fallback link; API errors/rate limits do not block navigation. Remote text is inserted with textContent, never innerHTML. No private repository, secret, workflow log or account data is exposed.

## Preservation contract

- Candidate is a new file; existing Diamond Horizon, Gen2 Mobile Search and archived/reference themes are untouched.
- All 20 observed Blogger widget IDs/order match the Gen2 source.
- Existing menu, visible mobile search, News/Travel/AI/Tools discovery cards, static-page routes, Diary and Thinking Room routes remain.
- Existing posts, article sources, page sources, affiliate catalogues and workflows are not changed.
- No Blogger import, layout change, page creation, post publication, DNS change or production deployment is performed by this PR.

## Validation

A new validator parses the candidate as XML and checks widget preservation, mobile menu/search, brand identity, GitHub activity panel, approved palette, existing routes and absence of unsafe navigation/code/secret references. The existing package validator and unit test suite run in the repository's existing GitHub Actions validation workflow.

## Device testing boundary

CI validates XML structure and static contracts. Real Blogger import/compiler behavior, Android Chrome visual appearance, tap targets, actual API rate-limit behavior, screen-reader output and live route resolution remain NOT TESTED until a preview/device check.
