# T-3 Blogger Theme Source Audit — 2026-12-04

## Decision summary

**Selected source candidate:** `TRTT-VOYAGE-ALL-LIVE/TRTT-Voyage-Generation-2-ULTIMATE.xml` (current main blob `bb85ac18e929588d1d5282d21855d7d7fb96a755`). It is the strongest current candidate for the TRTT Voyage Blogger theme because it uses the approved DR-DK palette, preserves the identified Blogger widget set, and avoids external script dependencies in the inspected source. This is a source-selection decision only, not a production import approval.

## Evidence from source inspection

- XML size: 13,945 characters at the inspected revision.
- Blogger widget IDs: 20 unique IDs; no duplicate IDs found.
- Palette includes all approved colors: `#11152D`, `#E98BAF`, `#B77991`, `#D6A542`, `#FFFFFF`, `#67E8F9`, `#FFD700`.
- No external script `src` reference found in the inspected XML.
- No `auto-publish`, `location.href`, `location.assign` or `location.replace` behavior found in the inspected XML.
- Existing validator: `scripts/validate_blogger_theme.py`; PR workflow: `.github/workflows/pr-validation.yml` runs the validator and broader repository checks on pull requests.
- Existing source review dated 2026-11-27 reports a local static validator PASS for its exact then-current candidate. That historical result is not a new test run for this T-3 task.

## Candidate comparison / do-not-use-as-master without redesign

| Source file | Observed state | Decision |
|---|---|---|
| `TRTT-Voyage-Generation-2-ULTIMATE.xml` | 13.9 KB; approved palette; 20 unique widgets | **Selected source candidate**, pending current PR checks and Blogger staging import |
| `assets/themes/trtt-lightweight-master-theme-final-master-mac-787950.xml` | ~98.9 KB; inspected CSS uses a different legacy palette | Hold; do not treat as current brand master |
| `blogger/TRTT-Voyage-Blogger-Theme.xml` | ~253 KB legacy candidate | Hold pending full audit and comparison |
| `trttnews24bd_2menus_theme.xml` | ~238 KB legacy candidate | Hold pending full audit and comparison |
| `trtt-theme.css` | ~8.2 KB; header and variables use an older purple/orange palette | Not the source of truth for the new DR-DK palette; audit its consumers before any update |

## Theme release gates

1. Keep the candidate in version control and validate XML well-formedness, widget IDs, menu destinations, palette, privacy and forbidden behavior.
2. Verify every public menu/footer URL and remove stale or unapproved destinations only after a correct replacement is confirmed.
3. Export and preserve a dated production Blogger theme backup and widget inventory.
4. Import the candidate into a separate staging/test Blogger blog; capture compiler/import result and widget warnings.
5. Test homepage, post, labels, search, pagination, comments, widgets, mobile/desktop rendering, keyboard access, contrast, broken links, structured data and Core Web Vitals.
6. Record failures and fixes; repeat staging validation after each change.
7. Present the evidence package for production approval. A GitHub merge, Netlify preview or static XML parse is not a Blogger production test.
8. Publish only after explicit authorization for the production Blogger action; retain rollback XML and post-import verification.

## Current blockers / non-claims

- Current production Blogger theme backup: **NOT PROVIDED / NOT VERIFIED**.
- Staging Blogger blog access/import: **NOT TESTED**.
- Blogger template compiler compatibility: **NOT TESTED**.
- Live widget migration, comments, pagination, mobile/desktop rendering: **NOT TESTED**.
- Production theme replacement or publishing: **NOT PERFORMED**.
- The current theme source contains a Tools menu URL pointing to a separately hosted Super App route; do not replace it until the replacement showroom URL is verified and live.

## T-3 accessibility work

A separate PR in the source repository adds a skip link, semantic primary/footer navigation, main/sidebar landmarks and visible keyboard focus styles, with validator assertions. Merge status must be checked from the live PR; this audit document does not claim that PR is merged.
