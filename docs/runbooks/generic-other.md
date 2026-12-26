# Other providers — generic recovery runbook

For providers without a dedicated runbook here. Owner-only: the human
enters every password/code on the provider's own site/app.

## Universal ladder

1. **Official password reset.** Find it from the provider's real sign-in
   page ("Forgot password?") — never from search ads or emailed links you
   didn't just request. Enter the account email; provider mails a reset
   link/code to the address on file. Owner completes it in their mailbox.
2. **Recovery email/phone on file.** Check the masked hints: is that
   mailbox/number still yours? If yes, receive the code there. If the
   hint points to a dead address, skip to the provider's account-recovery
   form (usually linked from the reset flow as "can't access these?").
3. **Authenticator / backup codes.** If 2FA was enrolled, use the app,
   security key, or saved one-time backup codes — entered by the owner
   on the provider page only.
4. **Signed-in session.** A still-signed-in browser/device/app may allow
   changing email/password/2FA without the old password (or with a
   lighter re-auth). Do the changes in that session first, then rotate.
5. **Support appeal.** When no channel works: open a ticket from the
   provider's official support site with the evidence pack below. Expect
   identity checks and possible refusal; keep the case timeline factual.

## Evidence pack (hash into case evidence before sending anything)

- Account username/email (identifier only in chat)
- Signup/verification and billing/receipt mails (dates, senders)
- Approximate creation date, past usernames/emails on the account
- Devices/browsers usually used; payment method last-4 if the provider asks
  through its official flow (never send full card data or codes in chat)

## Red flags

- Anyone asking you to share codes/passwords "to verify" — including mail
  that looks official. Real providers never need your code sent to them.
- Recovery services/social-engineering offerings online: ignore them.
  Use only the provider's official domains.

## After recovery

New password; update recovery contacts to controlled addresses; re-enrol
MFA; regenerate backup codes into your own password manager; audit active
sessions/tokens/devices. Record method + dates in intake (never secrets).
Then consider adding a dedicated runbook for this provider under docs/.
