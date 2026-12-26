# account-recovery-forensics — context

Separate sibling of `~/Projects/untrusted-lab` (same supervised/sandbox
preparation, copied tooling, independent cases/evidence/relay). Created
2026-12-11. OpenCode must be launched with this directory as the project
Location for `.opencode/opencode.jsonc` to apply.

## Scope

- **Providers covered:** GitLab, GitHub, Google, Microsoft, Apple, other
  (`docs/runbooks/*.md`). No single account is assumed — each recovery is a
  case (`cases/<slug>/`) created with `scripts/new-case.sh <slug>` and
  registered in `cases/INDEX.md`. Record only non-secret identifiers.
- **Recovery channels covered (ladder):** recovery email → phone/
  authenticator → backup/recovery codes → support appeal with ownership
  evidence (for the no-channel path). The human enters every secret/code
  themselves on the provider site; agents never see them (see AGENTS.md).
- **Forensics:** evidence originals under `cases/<slug>/evidence/files/`
  (git-ignored, edit-denied), SHA-256 manifest via
  `scripts/hash-evidence.sh`, analysis on copies, UTC timeline in intake.
- **RecoverMap MVP:** `tools/recovermap.py` scans case intake markdown and inventory files into `artifacts/graph.json`, drafts support appeal/recovery messages for X, GitHub, and Outlook, and catalogs screenshot filenames from `~/Pictures/Screenshots` (filenames only, no secrets).

## Trust ladder for execution (unchanged from untrusted-lab)

| Layer | Mechanism | Network | Use for |
| --- | --- | --- | --- |
| 0 Analysis | REA MCP, hash/file/strings | n/a | Unknown artifacts, first pass |
| 1 Sandbox | `tools/sandbox-run.sh` (bwrap) | none (opt-in) | Running targets, strace/gdb |
| 2 Relay | `tools/relay.py` unix-socket daemon → layer 1 | none (opt-in) | Repeated agent runs + audit |
| 3 Container | `container/podman-run.sh` (rootless) | none (opt-in) | Isolation from host libs |
| 4 Host | direct shell (supervised ask) | host | Lab tooling only, never targets |

## Layout

- `cases/_template/intake.md` — per-case template (provider, account
  identifier, channels inventory, timeline, outcome). Copy via new-case.sh.
- `cases/INDEX.md` — registry of cases (non-secret identifiers + status).
- `cases/<slug>/evidence/files/` — preserved originals (git-ignored)
- `cases/<slug>/evidence/manifest.sha256` — append-only hash manifest
- `cases/<slug>/work/` — working copies and analysis outputs
- `docs/runbooks/` — one recovery runbook per provider (verify URLs live)
- `targets/` — untrusted samples (ro binds; git-ignored) for forensics runs
- `tools/`, `container/`, `scripts/verify.sh` — copied from untrusted-lab,
  paths are project-relative so they work identically here
- `runtime/` — this project's relay socket (`relay.sock`, 0600), denied reads

## Tooling present / missing (this machine)

Present: `strace`, `gdb`, `bwrap`, `systemd-run`, `podman` (rootless, Alpine
image cached from untrusted-lab work), `gcc`/`clang`, `python3`, `bun`, `node`.
Missing (do not install without asking): `ltrace`, `bpftrace`, `perf`,
`sysdig`, `firejail`, `nsjail`, `npm`. Arch lab image build (optional):
`podman build -t localhost/untrusted-lab:arch container/`.

## Relay daemon

Transient user service (started 2026-12-11, verified `ping`/`run`):
`systemd-run --user --unit=account-recovery-relay --collect --property=WorkingDirectory=/home/athul/Projects/account-recovery-forensics python3 /home/athul/Projects/account-recovery-forensics/tools/relay.py serve`
Stop (user terminal): `systemctl --user stop account-recovery-relay`.
Restart after reboot with the command above. Sandbox CLI works without it.

## Decisions log

- 2026-12-11: Separate project from untrusted-lab; multi-provider,
  multi-channel scope ("all of the above"); per-case intake instead of one
  assumed account. Official recovery entry URLs checked reachable
  2026-12-11 (GitLab/Google 200; GitHub/Apple bot-gated to agents,
  Microsoft deep link flow-dependent — always verify in browser).
- 2026-12-11: Supervised loop identical to untrusted-lab, plus evidence
  edit-deny (`cases/*/evidence/**`) and watcher ignore for evidence files.
