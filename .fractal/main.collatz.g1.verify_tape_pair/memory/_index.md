---
name: memory
desc: |
  Persistent isolation record and verification artifacts for the pinned
  tape-pair docket.
tags: []
sources: []
created: 2026-07-30T09:22:49Z
updated: 2026-07-30T10:26:41Z
---

# memory

[[audits|audits]]: Audit ledger — one verdict entry per iteration, appended at AUDIT.

[[report/_index|report/]]: Independent refutation-charged verification report for the pinned
L600, L601, L599 tape-pair docket.

***

## Isolation record (PREPARE 43.1 — first iteration)

All read from command output, iteration 43.1:

- **Committed-clean / no-merge**: `git status` — branch
  `main.collatz.g1.verify_tape_pair`, nothing to commit; sole untracked path is
  this node's own seed scaffold `.fractal/main.collatz.g1.verify_tape_pair/`
  (expected, matches commissioning snapshot). No `MERGE_HEAD`.
  `git log --merges main.collatz.g1..HEAD` printed nothing.
- **Merge-base (recorded first iteration, compare literal hash every later
  PREPARE)**: `git merge-base HEAD main.collatz.g1` =
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` — equals the pin.
- **Pin resolves**: `git cat-file -e 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`
  exit 0.
- **Archive extraction works**: `git archive
  3b0c8dd015a468cb76a32bcfa4713e108c2b27e6 math/g1_tower | tar -tf -` lists the
  subtree (L217, L305, … present); artifact reads will use archive bytes only.
- **Subscription table EMPTY**: `fractal radio subs` printed the CSV header
  only — nothing auto-wired, nothing to unsubscribe.
- **Inbox arrivals (sealed, logged unread)**: UUID `5CC529CC`, sender
  `main.collatz.g1`, priority 7, subject "Commission: tape-pair docket #3
  (L600, L601, L599), pin 3b0c8dd0" — the commission itself; not KILL/STOP;
  body not read.
- **Seed integrity**: `grep -rn '{{' …/steps/` printed nothing.
