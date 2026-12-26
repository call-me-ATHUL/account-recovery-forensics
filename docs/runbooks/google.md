# Google account — recovery runbook

Owner-only. The human answers Google's prompts and enters every
code/password themselves. Google's flow is adaptive: it may skip straight
to recovery questions or your phone depending on risk signals.

## Entry points (verify in browser before use — flows change)

- Account recovery: https://accounts.google.com/signin/recovery
- Google Account Help → "Recover your Google Account" (support.google.com/accounts)

## Channel ladder

1. **Signed-in device / phone prompt.** If a phone or another signed-in
   device is recognised, Google may offer "Yes, it's me" / tap-to-confirm.
   Use it first — it's the strongest signal.
2. **Recovery phone SMS / authenticator.** Codes sent to the recovery
   phone, Google Authenticator / app prompts, or a security key, as
   enrolled. Owner enters codes directly on Google's page.
3. **Recovery email.** A code/link may be sent to the recovery email
   address on file. Owner opens that mailbox themselves.
4. **Recovery questions / account details.** Last password you remember,
   approximate creation date, old labels/folders — Google weighs these
   weakly and may impose a waiting period before access is restored
   (especially after changes). Don't rush repeated attempts; follow the
   on-screen waiting-period instructions exactly.
5. **Workspace (employer/school) accounts:** an admin can reset access —
   contact that organisation's admin instead of the consumer flow.
   Advanced Protection accounts have a specialised (stricter) recovery path.

## Evidence/appeal notes

There is no general manual override for consumer Google accounts; evidence
helps mainly by answering Google's own questions accurately. Preserve old
Google mail (welcome/verification messages) in the case evidence — hashed —
in case the flow asks for account-history details.

## After recovery

Change password; confirm recovery email + phone are current and controlled
by you; re-check 2-Step Verification enrolments; review third-party access
and recent security activity in the Google Account dashboard; save backup
codes (for 2-Step) in your own password manager — never in this project.
Record method + dates in intake (never secrets).
