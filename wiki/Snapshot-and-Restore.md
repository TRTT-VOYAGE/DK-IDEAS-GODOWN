# Snapshot and Restore Policy

- Preserve original repository history and upstream attribution.
- Keep snapshots clearly labelled with source repository, commit and date.
- Never claim a backup is restorable until a restore/read-back test passes.
- Do not overwrite an existing snapshot; create a new dated snapshot or append a manifest entry.
- Exclude secrets and sensitive private records from public destinations.
- Record integrity checks and any missing files as NOT VERIFIED.
