# Affiliate Operations Playbook

This playbook defines a safe, provider-neutral operating model for TRTT Voyage affiliate work. It is documentation for planning and review; it does not claim that provider APIs, automated imports, dashboards, or revenue tracking are implemented.

## Product boundary

Affiliate Compass organizes TRTT-owned affiliate links, campaigns, content placements, and performance observations. It complements partner dashboards rather than replacing them.

- Keep Travelpayouts as the source of truth for provider-side clicks, bookings, commissions, and payment status.
- Store only the minimum metadata needed to manage TRTT links and content placements.
- Never fabricate rates, availability, commission amounts, conversion data, or performance claims.
- Keep provider credentials outside source control. Documentation may name secret variables but must never contain their values.
- Keep TRTT Voyage data and any other brand or partner data logically separate.

## Core records

A future implementation should use stable IDs and explicit timestamps for these records:

| Record | Minimum fields | Purpose |
|---|---|---|
| Partner | partner_id, provider, display_name, status, official_url | Identify the affiliate provider and relationship |
| Link | link_id, partner_id, destination_url, tracking_url, label, status, created_at, updated_at | Maintain approved destination and tracked URLs |
| Campaign | campaign_id, name, channel, start_date, end_date, status | Group related promotional activity |
| Placement | placement_id, campaign_id, link_id, content_url, location, published_at | Connect a link to a specific content placement |
| Metric snapshot | snapshot_id, partner_id, period_start, period_end, metric_name, metric_value, unit, source, captured_at | Preserve dated observations with provenance |

Do not treat a missing value as zero. Keep currency, timezone, measurement period, and source alongside every metric.

## Link lifecycle

1. **Propose** — record the partner, destination, intended audience, and content purpose.
2. **Verify** — check the destination and tracking URL in the provider's own interface; confirm that the link belongs to the correct account and program.
3. **Approve** — record the reviewer and approval date before public use.
4. **Publish** — place the approved link in relevant content with clear disclosure where required.
5. **Monitor** — capture dated provider-reported metrics without changing their meaning or attribution window.
6. **Review** — check broken destinations, expired campaigns, policy changes, and stale placements.
7. **Retire** — mark links inactive and preserve their history; do not silently erase records.

## Measurement rules

- Distinguish clicks, outbound sessions, bookings, confirmed transactions, commissions, and paid earnings.
- Never compare metrics with different periods or attribution windows without explaining the difference.
- Label provider-reported values with their provider and capture date.
- Treat analytics-platform events as separate observations, not proof of provider-attributed sales.
- Report unavailable or unverified metrics as “not available” or “not verified”, never as zero.
- Keep a record of manual corrections and their reasons.

## Editorial and compliance checks

Before a placement goes live, verify:

- The destination matches the article or tool context.
- The link is current and resolves to the intended destination.
- Affiliate disclosure is clear, visible, and appropriate for the audience and jurisdiction.
- Claims about price, availability, savings, or earnings are supported by current sources.
- The content remains useful without requiring a click.
- Tracking parameters do not expose personal or sensitive information.

## Privacy and security

- Do not put personal data, access tokens, or provider credentials in URLs, logs, screenshots, commits, or reports.
- Avoid collecting user-level browsing or booking data unless there is a documented lawful basis and a necessary product purpose.
- Apply least privilege to any future provider integration.
- Keep secrets in approved secret storage and refer to names only in documentation.
- Define retention and deletion rules before introducing user-level data.

## Operational review checklist

- [ ] Partner and program are verified in the provider account.
- [ ] Destination and tracking URLs are tested.
- [ ] Link status and owner are recorded.
- [ ] Campaign and placement metadata are complete.
- [ ] Affiliate disclosure is present where required.
- [ ] Metrics include source, period, unit, and capture date.
- [ ] No secrets or personal data are present in the record.
- [ ] Retired links remain traceable and are no longer used in new content.

## Implementation status

This repository currently contains governance and planning documentation. The playbook above is a proposed operating specification, not evidence that a database, provider integration, analytics pipeline, or user interface exists. Implement those capabilities only through separately scoped, tested pull requests.
