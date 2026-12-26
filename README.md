# account-recovery-forensics

Prepared OpenCode project for **account recovery** (your own external
accounts — GitLab, GitHub, Google, Microsoft, Apple, other) and
**forensics** (evidence preservation + untrusted-artifact analysis), with
the same supervised loop and layered sandboxing as `~/Projects/untrusted-lab`.
Read `AGENTS.md` (rules) and `CONTEXT.md` (map) first.

## Start a case

```bash
cd ~/Projects/account-recovery-forensics
scripts/new-case.sh <slug>            # scaffold cases/<slug>/
# fill provider + account identifier (non-secret) and channels in
# cases/<slug>/intake.md; add a row to cases/INDEX.md
# follow docs/runbooks/<provider>.md — you enter every code/password
# yourself on the provider's site; agents never see secrets
```

Recovery ladder in every runbook: recovery email → phone/authenticator →
backup codes → support appeal. No working channel? The runbook's appeal
pack (old mails, receipts, creation-era evidence) is the path.

## RecoverMap MVP

```bash
python3 tools/recovermap.py                       # scan inventory -> artifacts/graph.json & support_drafts.json
# outputs graph.json (relationships between cases, providers, channels, screenshots)
# and support_drafts.json (appeal/recovery text templates for X, GitHub, and Outlook)
# catalogs screenshot filenames from ~/Pictures/Screenshots (filenames only, zero secrets)
```

```bash
# preserve originals, hash BEFORE analysis (append-only manifest)
cp <evidence> cases/<slug>/evidence/files/
scripts/hash-evidence.sh <slug> cases/<slug>/evidence/files/<file>

# analyse copies only; execute untrusted artifacts only in sandbox:
tools/sandbox-run.sh --strace -- /work/<copy>     # or relay/podman; see CONTEXT.md
scripts/verify.sh                                  # smoke-check all layers
```

## Guardrails

- Secrets never enter chat, case files, argv, or artifacts. Codes are
  entered by you on the provider site; if one lands in chat, treat it as
  burned and rotate after use.
- Evidence originals are edit-denied and git-ignored; analysis happens on
  copies; hashes + UTC timeline elements are recorded per case.
- Supervised loop: sandbox/relay exec allowlisted, host shell asks,
  `sudo`/`pkexec`/`systemctl` denied. Relay daemon (unix socket, 0600) —
  start/stop commands in `CONTEXT.md`.

Local-only by design: no new listening TCP services, no database, no
firewall/DNS changes — consistent with this machine's hardening.
