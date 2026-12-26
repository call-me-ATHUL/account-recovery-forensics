# Microsoft account — recovery runbook

Owner-only. The human enters every code/password on microsoft.com/live.com
pages themselves; the agent explains and documents only.

## Entry points (verify in browser before use — flows change)

- Sign-in: https://account.live.com/ → "Forgot password?" / can't access
- Account recovery form: https://account.live.com/acsr (flow-dependent;
  reach it from the official sign-in help rather than trusting a deep link)
- Microsoft Support: support.microsoft.com → account access help

## Channel ladder

1. **Recovery email / phone on file (primary).** The reset flow sends a
   one-time code to the recovery address/phone shown (partially masked).
   Owner receives it in their own mailbox/device and enters it on
   Microsoft's page. If the masked hint is an address you no longer
   control, stop and use step 3.
2. **Authenticator / signed-in device.** Microsoft Authenticator approval,
   Windows Hello / trusted device prompts, or backup code if you saved one
   (two-step verification backup code). Approve/enter yourself.
3. **Recovery form (acsr).** When no code channel works, Microsoft's
   recovery form asks for: an email you can read today, old passwords,
   account-creation details, and recent purchase/subject-line evidence
   (e.g. old order/receipt mail, Xbox billing history). Fill it in fully
   and accurately in one submission; Microsoft reviews and replies to the
   contact email you gave (allow days; check spam). Multiple weak attempts
   hurt more than one strong one.
4. **Work/school (Entra) accounts:** your organisation's IT admin controls
   reset/MFA — contact them; consumer flows don't apply.

## Evidence/appeal notes

Preserve (hashed, in case evidence): old Microsoft verification/receipt
mails, order IDs, subscription records, approximate creation date, devices
used. These feed the acsr form's questions — accuracy matters, guessing
doesn't help.

## After recovery

Rotate password; update recovery email/phone to addresses you control;
re-enrol two-step verification (authenticator preferred); save the backup
code in your own password manager; review sign-in activity and devices.
Record method + dates in intake (never secrets).
