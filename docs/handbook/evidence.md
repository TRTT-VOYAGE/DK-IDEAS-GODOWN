# Evidence and change records

## Status labels

| Label | Meaning |
|---|---|
| PASS | A named integrity, test or restore check succeeded on the stated material. |
| FAIL | A named check ran and failed; preserve the output. |
| NOT TESTED | No check or restore was performed. |
| NOT VERIFIED | Available evidence does not establish source, integrity or ownership. |
| BLOCKED | A specific permission, owner decision or dependency prevents progress. |

## Minimum record for a preserved item

- Source repository full name and immutable ID, or original source URL.
- Source branch/ref and commit SHA, if applicable.
- Capture date and method.
- License, author and provenance notes.
- Destination path and resulting commit SHA.
- Integrity method and exact result.
- Isolated restore test, if recovery is claimed.
- Owner approval and target repository for any promotion.

## Preservation rule

Maintain append-only evidence. Add dated corrections; do not rewrite or erase the history of earlier snapshots, ideas or failed restore attempts.
