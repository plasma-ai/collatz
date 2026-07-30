---
name: isolation
title: isolation
desc: |
  The vehicle's isolation baseline (merge-base, clean-tree, pin, archive
  extraction, subscriptions) and the fences in force: search hygiene,
  the never-read set, live-ledger read mechanics.
tags: []
sources: []
created: 2026-07-30T12:42:01Z
updated: 2026-07-30T12:42:01Z
---

# isolation

The vehicle's isolation baseline — every PREPARE re-runs these checks and
compares against the values here; a mismatch is an isolation breach (fail-loud,
radio the commissioner, no verification work over it).

## Baseline (recorded at the vehicle's first PREPARE)

- **Merge-base** `git merge-base HEAD main.collatz`:
  `9aa42d28895e4c5b6217a0f5689aece0578e8624` — must never move (a moved base
  whose cause my own probes establish as outward integration of my own commits
  is pre-adjudicated per the seed: record cause, re-record base, proceed).
- **Committed-clean**: `git status` clean except the untracked own node dir
  `.fractal/main.collatz.verify_second_cycle_b/`; no MERGE_HEAD; 
  `git log --merges main.collatz..HEAD` prints nothing.
- **Pin resolves**: `git cat-file -e 91c1fca6f2386723ecd7151886b2c49aaa4deac2`
  → exit 0.
- **Artifact from committed bytes**: `git archive` of the pin over the three
  lot dirs plus `math/lemmas.md`, extracted to the node's `tmp/frozen` — 18
  files; the extraction contains NO `evidence/verify/` first-cycle surfaces.
  All lot reads come from `tmp/frozen`, never a worktree. (The exact command
  is recorded in `tmp/prepare_notes.md` and re-runs each PREPARE.)
- **Subscriptions**: two auto-wired rows (main.collatz public + outbox) removed
  BEFORE any consumption (inbox 0 total at removal); `fractal radio subs` now
  header-only. Caught-and-fixed with the blind held, per the verify charter.
- **Inbox arrivals log**: none so far (0 total). Seal holds until the verdict
  files; sole exception KILL/STOP from the commissioning parent.

## Fences in force

- Search hygiene: every archive search path-scoped to the lot dirs (use the
  `tmp/frozen` extraction); repo-wide searches FORBIDDEN; unlocatable surface →
  STOP and radio, never broaden.
- Never-read set: `.fractal/main.collatz.verify_second_cycle*/` (predecessor
  vehicle's work; own seed excepted), `.fractal/main.collatz.g0.verify_area2_shell/`,
  `.fractal/main.collatz.g1.verify_mint_wave_a/`,
  `.fractal/main.collatz.g1.verify_mint_wave_b/`, and any `evidence/verify/`
  records those vehicles filed.
- Live-ledger reads for (e) checks: `git show main.collatz:math/lemmas.md`
  (read-only; breaches nothing).
