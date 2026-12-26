# GitHub (github.com) — account recovery runbook

Owner-only. The human enters every password/code on github.com themselves;
the agent only opens pages, fills email/username, explains, and documents.
(Note: agent/browser fetches of github.com may be bot-gated — the owner
driving their own browser is the reliable path.)

## Entry points (verify in browser before use — flows change)

- Password reset: https://github.com/password_reset
- Docs: "Recovering your account if you lose your password" and the lost-2FA
  recovery docs under docs.github.com → Authentication → Keeping your
  account and data secure.

## Channel ladder

1. **Recovery email (primary).** At the password-reset URL, enter the
   account email (or username). GitHub emails a reset link/code to the
   address on file; the owner opens their mailbox and completes it.
2. **Phone/Authenticator (2FA).** On sign-in, use your authenticator app,
   GitHub Mobile confirmation, SMS (if enrolled), or a security key —
   whichever was set up. Enter/approve yourself.
3. **Backup recovery codes.** If no 2FA method works, GitHub sign-in offers
   "Use a recovery code" (16 codes generated when 2FA was enabled). Owner
   enters one themselves; generate a fresh set after getting back in.
4. **Lost 2FA + no codes.** Follow GitHub's official account-recovery flow
   for lost 2FA from the sign-in help links. GitHub support may run an
   identity-verification process; it can take time and may decline.
5. **Closed/renamed accounts:** a username being free or a profile gone
   does not imply recoverability — confirm status via the reset flow.

## Support appeal pack (no working channel)

Collect (hash originals into `cases/<slug>/evidence/` first): account
username, signup/confirmation and email-change mails, approximate creation
date, public profile/repository history under your control. Keep the
appeal factual; never send passwords/codes unless GitHub's official
verification flow asks for them in that flow.

## After recovery

Rotate password; re-enrol 2FA (authenticator + a hardware key if possible);
regenerate backup codes into your own password manager (not this repo);
review authorised apps, SSH keys, tokens, and active sessions; revoke
anything unrecognised. Record method + dates in intake (never secrets).
