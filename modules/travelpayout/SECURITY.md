# Security Policy — TRTT Voyage Partner Hub

## Scope

This is a static HTML/CSS/JavaScript directory. It contains public affiliate URLs and the public marker `787950`. It must not contain API keys, access tokens, passwords, private contact details or booking/customer data.

## Reporting

Please report suspected vulnerabilities privately through the repository's GitHub Security tab where available. Do not publish exploit details in a public issue.

## Security controls in this version

- No server-side endpoints, database, authentication or secrets are used.
- External partner links are HTTPS and use `noopener noreferrer`, `nofollow` and `sponsored`.
- Partner cards are rendered with DOM text nodes; partner data is not inserted as HTML.
- No third-party scripts or analytics are loaded.
- GitHub Actions runs static catalog/source validation.

## Future integrations

Provider APIs, booking widgets, webhooks, analytics and conversion imports must be reviewed separately. Credentials, if later required, must be stored only in approved GitHub Secrets or a suitable server-side secret manager and must never be embedded in browser code.
