# ECC / Heretic Suite v2.1

Termux-compatible provider gateway, truthful model routing, and sanitized telemetry adapters.

## Reconstruct the verified ZIP archive

The GitHub branch stores the binary archive as 14 Base64 text chunks.

```bash
: > ECC_HERETIC_SUITE_v2.zip
for part in $(seq -w 0 13); do
  base64 --decode "ECC_HERETIC_SUITE_v2.chunk.${part}.b64" >> ECC_HERETIC_SUITE_v2.zip
done
printf '%s  %s\n' 'dbb8af8d67c068aba88e57149918d1440ec2c12d680b6264625c451d5ef5aaa3' 'ECC_HERETIC_SUITE_v2.zip' | sha256sum --check
unzip -q ECC_HERETIC_SUITE_v2.zip
```

Local verification:
- 11 Python unit tests passed.
- Python source compilation passed.
- TypeScript 5.8.3 strict type-check passed.
- No API keys or non-empty secrets are included.
- Missing providers return explicit unavailable/error states; no synthetic success output is generated.

See the archived `README.md` and `SECURITY.md` for Termux setup, provider configuration, Supabase/PostHog telemetry, and security boundaries.
