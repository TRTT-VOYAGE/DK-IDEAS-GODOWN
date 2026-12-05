# Troubleshooting

## Source or provenance is unclear

Do not claim ownership. Record the original source, author where known, license, retrieval date and unresolved rights questions. Mark uncertain material NOT VERIFIED.

## A snapshot appears incomplete

Compare source and destination inventories, file sizes and checksums where available. Do not overwrite the original snapshot while investigating.

## A restore fails

Preserve the failed test output, identify the missing dependency or file, and report FAIL. Do not describe a backup as recoverable until an isolated restore test succeeds.

## MkDocs build fails

Install mkdocs==1.6.1, run mkdocs build --strict, and fix missing nav paths or internal links. Existing Wiki source files outside docs/ should be linked by their GitHub URL, not treated as part of the rendered site.

## A promotion is requested

Require explicit owner approval, an exact target repository and a file-level scope. Do not silently fan out copies or changes.
