---
name: isolation_baseline
title: Isolation baseline — verify_weld_wave_2
desc: |
  First-iteration command outputs that anchor the verify vehicle's isolation
  checks.
tags: []
sources: []
created: 2026-07-31T00:49:02Z
updated: 2026-07-31T00:49:02Z
---

# Isolation baseline — verify_weld_wave_2

First recorded at iteration 74.1 (PREPARE). Every later iteration re-runs the
commands and compares literal output against this file.

- Merge-base (`git merge-base HEAD main.collatz.research`):
  `225143173acd75c6a26938345b88c5fa1f6f7bd4`
  (equals the frozen-artifact pin — the node branched at the pin, unmoved.)

- Frozen pin resolves: `git cat-file -e 225143173acd75c6a26938345b88c5fa1f6f7bd4` → exit 0.

- Committed-clean at 74.1 PREPARE: `git status` shows only the untracked
  `.fractal/main.collatz.research.verify_weld_wave_2/` (this node's own seed,
  to be committed at COMMIT); `git rev-parse -q --verify MERGE_HEAD` → exit 1
  (no MERGE_HEAD); `git log --merges main.collatz.research..HEAD` → empty;
  conflict-marker grep over math/ wiki/ helm/ → only the documentation line
  `wiki/math_authoring.md:74` quoting the grep command itself (committed doc
  text at the pin, not residue).

- Subscription table (`fractal radio subs`) → EMPTY (header row only); nothing
  auto-wired, nothing to unsubscribe.

- Inbox at 74.1 PREPARE (`fractal radio messages`) → 0 unread, 0 total; no
  arrival UUIDs to log; no KILL/STOP.

- Artifact read discipline: all docket artifacts extracted via
  `git archive 225143173acd75c6a26938345b88c5fa1f6f7bd4` into node tmp/, never
  read from any working tree.
