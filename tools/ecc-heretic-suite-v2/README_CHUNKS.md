# ECC / Heretic Suite v2.1

Termux-compatible provider gateway, truthful model routing, and sanitized telemetry adapters.

## Reconstruct and verify the source archive

The repository stores the archive as 14 Base64 chunks. One chunk currently contains a malformed Base64 segment. The recovery tool tests a single-character insertion against the committed SHA-256 manifest and writes only to the output path; it never changes the original chunks or tracked ZIP.

```bash
python3 reassemble_archive.py --self-test
python3 reassemble_archive.py --directory . --output /tmp/ECC_HERETIC_SUITE_v2.recovered.zip
unzip -t /tmp/ECC_HERETIC_SUITE_v2.recovered.zip
unzip -q /tmp/ECC_HERETIC_SUITE_v2.recovered.zip
```

The CI workflows use the same standard-library-only recovery routine, verify the expected SHA-256, validate ZIP CRCs and required source members, then run Python unit tests, Python compilation and strict TypeScript type-checking.

Local verification reported before archive packaging:
- 11 Python unit tests passed.
- Python source compilation passed.
- TypeScript 5.8.3 strict type-check passed.
- No API keys or non-empty secrets are included.
- Missing providers return explicit unavailable/error states; no synthetic success output is generated.

See the archived `README.md` and `SECURITY.md` for Termux setup, provider configuration, Supabase/PostHog telemetry and security boundaries.
