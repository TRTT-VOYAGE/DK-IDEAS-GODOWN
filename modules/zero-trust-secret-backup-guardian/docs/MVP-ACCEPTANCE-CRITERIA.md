# MVP Acceptance Criteria and Verification Plan

## Release gate

No component may be described as implemented until its code exists, tests pass, and the behavior is verified in the target environment. Documentation-only completion must remain labelled as such.

## Stage 1 — Local secret scanner

- [ ] Scan staged files and selected repository paths without network access by default.
- [ ] Detect representative synthetic API-key, token, private-key, and password patterns.
- [ ] Never print the matched value; output only file path, line number, rule ID, and confidence.
- [ ] Support documented exclusions with rationale and expiry.
- [ ] Exit non-zero on high-confidence findings and scanner errors.
- [ ] Include synthetic fixtures only; no real credentials in tests.
- [ ] Test binary files, large files, generated files, and encoding edge cases.

**Pass evidence:** test report, scanner version, fixture inventory, and redacted sample output.

## Stage 2 — CI gate

- [ ] Run on pull requests and protected-branch pushes.
- [ ] Fail closed if the scanner cannot execute.
- [ ] Do not upload source snippets or matched secret values as artifacts.
- [ ] Explain remediation: revoke/rotate first, then remove the exposure safely.
- [ ] Allow a documented, reviewable exception path without disabling the whole gate.

**Pass evidence:** successful workflow run plus a synthetic leak test proving the job fails without exposing the value.

## Stage 3 — Backup manifest and transfer

- [ ] Record source repository, ref, commit SHA, timestamp, destination identifier, and checksum algorithm.
- [ ] Keep credentials out of manifests and logs.
- [ ] Encrypt payloads before transfer; manage keys separately.
- [ ] Use narrowly scoped, independently managed destination credentials.
- [ ] Verify destination ref/SHA and checksum after transfer.
- [ ] Preserve prior known-good recovery points.

**Pass evidence:** redacted manifest, checksum comparison, access-scope review, and successful isolated restore.

## Stage 4 — Restore drill

- [ ] Require explicit human authorization.
- [ ] Restore to an isolated branch or disposable environment.
- [ ] Verify commit identity, file integrity, and expected repository structure.
- [ ] Never overwrite the source repository automatically.
- [ ] Record the outcome and any missing objects or files.

**Pass evidence:** restore report, source/destination SHA comparison, and reviewer sign-off.

## Required negative tests

- Scanner crashes or times out.
- A synthetic credential is present.
- The CI log renderer receives a matched secret.
- Destination credentials are invalid or under-scoped.
- Destination ref points to an unexpected commit.
- Checksum mismatch occurs.
- Backup destination is unavailable.
- Restore authorization is absent.
- An allowlist entry is expired.

Expected behavior: no false PASS; no secret value disclosure; no destructive fallback.

## Current repository verification

At the time this specification was added, the repository contained a short README and no verified scanner, CI gate, backup coordinator, encryption implementation, manifest generator, or restore utility. All implementation checkboxes above remain unchecked until code and runtime evidence are supplied.
