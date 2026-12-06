# Structured Godown Intake

Use the resource-intake template when adding an idea, repository, reference, experiment, or preserved archive to the private warehouse.

## Files

- \`templates/resource-intake.template.json\` — copy this file and replace every placeholder.
- \`records/\` — validated, machine-readable intake records.
- \`../scripts/validate_intake_record.py\` — dependency-free, fail-closed validator.
- \`../tests/test_validate_intake_record.py\` — policy-boundary unit tests.

## Validate

From the repository root:

\`\`\`bash
python scripts/validate_intake_record.py --template intake/templates/resource-intake.template.json
python scripts/validate_intake_record.py intake/records/DRDK-INTAKE-001.json
python -m unittest tests.test_validate_intake_record -v
\`\`\`

## Required boundaries

- Repository, reference, and archive records need a canonical HTTPS source URL.
- Record the source commit as a full 40-character Git SHA when one is known.
- Unknown, missing, or NOASSERTION license status cannot be marked approved for reuse.
- Reuse approval requires explicit owner approval plus license, security, dependency, privacy, and duplicate-check gates to be PASS.
- Implementation and OS-AI transfer require explicit owner approval.
- OS-AI transfer additionally requires approved reuse, implemented promotion, and all review gates to pass.
- Unknown fields fail closed. Do not add tokens, secrets, credentials, or personal data to intake records.

A valid intake record is evidence of structured capture only. It is not legal clearance, security certification, production approval, or permission to copy code.
