# GitLab (gitlab.com) — account recovery runbook

Owner-only. The human enters every password/code on gitlab.com themselves;
the agent only opens pages, fills email/username, explains, and documents.

## Entry points (verify in browser before use — flows change)

- Password reset: https://gitlab.com/users/password/new
- Sign-in help / username: https://gitlab.com/users/sign_in (help links)
- Docs for lost 2FA/backup codes: search "two-factor recovery" on docs.gitlab.com

## Channel ladder

1. **Recovery email (primary).** At the password-reset URL, enter the
   account email. GitLab emails a reset-confirmation link to that inbox;
   the owner opens their mailbox themselves and clicks it, then sets a new
   password. Link expiry is short — request a fresh one if it lapses.
2. **Phone/authenticator (if 2FA was on).** On the 2FA prompt use
   "authenticator app" (TOTP) or a hardware key, as enrolled. Enter codes
   yourself; never paste them into chat.
3. **Backup codes.** If TOTP device is lost, sign-in offers a backup-code
   option (codes generated when 2FA was enabled, shown once). Owner enters
   one code themselves; each code works once — generate fresh codes after
   regaining access.
4. **Email-on-file is itself lost.** You generally cannot change the
   account email without access. This becomes a support appeal (below):
   GitLab support verifies ownership case-by-case.
5. **Self-managed instances** (not gitlab.com): a server admin can reset a
   password / 2FA for users. Ask that admin; the steps differ per instance.

## Support appeal pack (no working channel)

Collect (hash originals into `cases/<slug>/evidence/` first): account
username, signup/confirmation emails, any GitLab system mail showing the
account email, approximate creation date, signed-in device details.
Don't send codes/secrets to support unless their official ticket flow
asks — never to addresses in unsolicited mail.

## After recovery

Rotate password; re-enrol 2FA; generate and save fresh backup codes in
your own password manager; confirm the account email is current; review
active sessions/SSH keys/personal access tokens and revoke unknown ones.
Record method + dates in the case intake (never the secrets).
