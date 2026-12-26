# Case: social-logins

> Fill in non-secret fields only. NEVER add passwords, one-time codes,
> backup codes, tokens, cookies, or recovery-email contents to this file.
> The human enters every secret directly on the provider's site/app.

- **Provider:** x (primary) · grok via X SSO · cursor via email magic link
- **Account identifier:** X: syntax_mind · email athulpsudher05@gmail.com · Grok/Cursor: not yet verified
- **Runbook:** docs/runbooks/generic-other.md (X/Grok/Cursor sign-in; no dedicated runbooks yet)
- **Goal:** sign in to X, Grok, Cursor in Opera GX (user enters all secrets/codes)
- **Opened (UTC):** 2026-12-11
- **Status:** in-progress — X pending-face-check; Grok/Cursor not-started (detail in data/accounts.sqlite)

## Channels inventory (tick what the owner still has)

- [x] Recovery email inbox (can open it, receive reset mail)
- [ ] Phone number on file (SMS/voice)
- [ ] Authenticator app / security key still enrolled
- [ ] Backup/recovery codes saved (location: owner's password manager — not here)
- [ ] Existing signed-in device/session still available
- [ ] None — support-appeal path (see runbook)

## Timeline (UTC, append-only)

- 2026-12-11T18:50:23Z — case opened; verification check: browser connected, x.com signed-out (no prior session), email submitted, Confirm with Face dialog open (not logged in).
- 2026-12-11T18:50:23Z — account state persisted to data/accounts.sqlite (x=pending-face-check, grok/cursor=not-started); verification snapshot hashed in evidence/manifest.sha256. No secrets stored.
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
