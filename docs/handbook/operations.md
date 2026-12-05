# Operating guide

## Intake and preservation

1. Identify the source, original owner and license/provenance.
2. Record source URL, repository ID, branch/ref, commit SHA and capture date where applicable.
3. Classify the item as owner-authored, third-party, imported snapshot, research reference or unverified.
4. Preserve original structure and notices.
5. Do not delete, overwrite, flatten or bulk-migrate existing records.
6. Obtain owner approval before promoting an idea or snapshot into another repository.
7. Verify integrity after a copy; for recovery claims, run an isolated restore test.
8. Record exact commands, outputs and limitations.

## Repository-specific boundary

Do not delete, flatten, overwrite or bulk-migrate existing idea records or imported snapshots. A copied item is not automatically original TRTT work. Promote an idea only through explicit owner review and a named target repository.

## Change procedure

All changes use a feature branch and pull request. Run mkdocs build --strict for handbook edits, review the diff and fetch files back from GitHub before integration.
