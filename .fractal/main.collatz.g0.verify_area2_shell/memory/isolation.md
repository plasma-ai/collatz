---
name: isolation
desc: Isolation-fence check results per iteration (PREPARE), carried into the report's independence section.
tags: []
sources: []
created: 2026-07-30T02:45:48Z
updated: 2026-07-30T02:45:48Z
---

# isolation

Frozen artifact pin: `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` (branch `main.collatz.g0`).

## Iteration 31.1 (PREPARE)

All checks read from command output:

1. **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g0.verify_area2_shell/steps/` printed nothing (exit 1) — no unfilled slots.
2. **Committed-clean / no merge**: `git status` shows only the node's own untracked `.fractal/main.collatz.g0.verify_area2_shell/` directory; no uncommitted tracked edits, no `MERGE_HEAD` (checked: "no MERGE_HEAD"), no conflict markers. `git log --merges main.collatz.g0..HEAD` printed nothing.
3. **Base recorded (first iteration)**: `git merge-base HEAD main.collatz.g0` = `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` — equals the frozen pin. Later iterations compare against this literal hash.
4. **Seed pin intact**: `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` succeeded; `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa --list` succeeded — artifact readable from committed bytes.
5. **Subscription table**: two auto-wired subscriptions found (sub 95 outbox, sub 96 public, both to `main.collatz.g0`, created 2026-07-30T02:45:49Z at node creation). Inbox at check time: 0 total / 0 unread — nothing was ever consumed through them; feed never listed or read. Both unsubscribed (`fractal radio unsub`); `fractal radio subs` now prints an empty table. Repair of auto-wiring per profile, not contamination.
6. **Inbox seal**: `fractal radio messages` — 0 total, 0 unread. No arrivals to log; no KILL/STOP.

## Iteration 31.2 (PREPARE)

All checks read from command output:

1. **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g0.verify_area2_shell/steps/` printed nothing (exit 1) — no unfilled slots.
2. **Committed-clean / no merge**: `git status` prints "nothing to commit, working tree clean" (31.1's products committed at `05ce69ce`); "no MERGE_HEAD"; `git log --merges main.collatz.g0..HEAD` printed nothing (exit 0).
3. **Base unmoved**: `git merge-base HEAD main.collatz.g0` = `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` — literal match to the hash recorded at 31.1 and to the frozen pin. No upstream integration.
4. **Seed pin intact**: `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` succeeded ("pin-resolves"); `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa README.md | tar -t` listed `README.md` — artifact readable from committed bytes.
5. **Subscription table EMPTY**: `fractal radio subs` prints the header row only — nothing auto-rewired since 31.1's unsubscribe.
6. **Inbox seal**: `fractal radio messages` — 0 total, 0 unread. No arrivals to log; no KILL/STOP.

## Iteration 31.3 (PREPARE)

All checks read from command output:

1. **Seed integrity**: `grep -rn '{{' .fractal/main.collatz.g0.verify_area2_shell/steps/` printed nothing (exit 1) — no unfilled slots.
2. **Committed-clean / no merge**: `git status` prints "nothing to commit, working tree clean" (31.2's products committed at `7a0a77e1`); no `MERGE_HEAD` present; `git log --merges main.collatz.g0..HEAD` printed nothing (exit 0).
3. **Base unmoved**: `git merge-base HEAD main.collatz.g0` = `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` — literal match to the hash recorded at 31.1 and to the frozen pin. No upstream integration.
4. **Seed pin intact**: `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` succeeded ("pin-resolves:yes"); `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa README.md | tar -t` listed `README.md` — artifact readable from committed bytes.
5. **Subscription table EMPTY**: `fractal radio subs` prints the header row only — nothing auto-rewired since 31.1's unsubscribe.
6. **Inbox seal**: `fractal radio messages` — 0 total, 0 unread. No arrivals to log; no KILL/STOP.
