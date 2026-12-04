# Threat Model and Trust Boundaries

## Scope

This document defines the security risks and design boundaries for a future secret-detection and repository-backup system. It is a design artifact, not evidence that a scanner, backup service, encryption layer, or deployment currently exists.

## Assets to protect

- Source code and repository history
- API tokens, deploy keys, private keys, passwords, and recovery credentials
- Backup archives, manifests, checksums, and restore metadata
- Repository ownership and access-control configuration
- Audit evidence needed to prove what was copied and what was restored

## Trust boundaries

1. **Developer workstation:** may be compromised or misconfigured; scanning should run locally without transmitting source by default.
2. **CI runner:** treat as ephemeral and untrusted after job completion; do not print secrets or upload raw environments as artifacts.
3. **Git hosting provider:** repository permissions and provider-side controls are external dependencies, not proof of backup independence.
4. **Backup destination:** must use a separate credential boundary and preferably a separate administrative account or provider.
5. **Key-management boundary:** encryption keys must be managed outside the backup payload and never stored beside ciphertext.
6. **Restore environment:** isolated by default; restored content is untrusted until integrity and malware checks complete.

## Threats and required mitigations

| Threat | Impact | Required mitigation |
|---|---|---|
| Secret committed accidentally | Account or service compromise | Pre-commit and CI scanning; redact findings; revoke/rotate exposed credential |
| False negative in scanner | Undetected credential exposure | Multiple detection patterns, regression corpus, documented limitations |
| False positive | Developer bypasses controls | Confidence levels, safe allowlist with rationale and expiry |
| CI log leaks matched value | Secondary credential exposure | Never echo matched text; redact before serialization |
| Backup credential compromised | Unauthorized access or tampering | Least privilege, short-lived credentials, rotation and separate identities |
| Mirror silently diverges | Recovery from stale or incomplete state | Record source and destination refs/SHAs; verify object availability |
| Backup overwritten or deleted | Loss of recovery point | Immutable/versioned retention where supported; protected deletion |
| Ransomware encrypts source and mirror | Loss of all copies | Independent destination credentials and isolated recovery copies |
| Malicious restore payload | Execution of hostile code | Restore into isolated environment; inspect before execution |
| Audit log includes secrets | Persistent leak | Allowlisted metadata schema; reject arbitrary environment dumps |

## Security invariants

- Secret values must never appear in logs, issue comments, PR descriptions, manifests, or test output.
- A scanner error is not a clean scan.
- A backup operation is not successful until the destination commit/ref and integrity evidence are verified.
- Restore is a separate, explicitly authorized operation.
- No automatic history rewrite, force push, or destructive cleanup.
- Every exception or allowlist entry has an owner, rationale, scope, and expiry.
- Credentials for reading source repositories must not automatically grant destructive access to backup destinations.

## Incident response

1. Stop propagation of the affected credential.
2. Revoke or rotate it with the issuing provider.
3. Identify affected repositories, refs, artifacts, and logs without copying the secret into the incident record.
4. Review access logs and determine whether unauthorized use occurred.
5. Remove exposed material from active branches where appropriate, using a separately approved history-rewrite plan if required.
6. Verify new credentials and backup access independently.
7. Record a redacted incident summary and follow-up controls.

## Residual risks

Pattern-based detection cannot guarantee that every credential will be detected. Encrypted backups do not protect against compromised keys or compromised destination accounts. Multiple copies under the same identity or administrative domain may fail together. These risks require periodic independent restore drills and access reviews.
