# Case: <slug>

> Fill in non-secret fields only. NEVER add passwords, one-time codes,
> backup codes, tokens, cookies, or recovery-email contents to this file.
> The human enters every secret directly on the provider's site/app.

- **Provider:** <gitlab | github | google | microsoft | apple | other: ____>
- **Account identifier:** <email or username — identifier only>
- **Runbook:** docs/runbooks/<provider>.md
- **Goal:** <e.g. regain access / reset password / export evidence>
- **Opened (UTC):** <YYYY-MM-DD>
- **Status:** intake | in-progress | blocked-needs-channel | appealed | recovered | closed-unrecoverable

## Channels inventory (tick what the owner still has)

- [ ] Recovery email inbox (can open it, receive reset mail)
- [ ] Phone number on file (SMS/voice)
- [ ] Authenticator app / security key still enrolled
- [ ] Backup/recovery codes saved (location: owner's password manager — not here)
- [ ] Existing signed-in device/session still available
- [ ] None — support-appeal path (see runbook)

## Timeline (UTC, append-only)

- <date time> — case opened; channels inventoried.
- 

## Evidence

- Originals in `evidence/files/`; hashes appended to
  `evidence/manifest.sha256` via `scripts/hash-evidence.sh <slug> <file>...`
  BEFORE analysis. Work on copies in `work/`.

## Outcome (fill at close-out; methods/dates only, never secrets)

- **Result:** <recovered | appealed-pending | unrecoverable>
- **Method that worked:** <recovery email | phone | backup codes | support>
- **Hardening done after:** password rotated ☐ · MFA re-enrolled ☐ ·
  backup codes saved by owner ☐ · recovery email/phone updated ☐
- **Closed (UTC):**
