---
name: isolation_baseline
desc: Isolation checks recorded per iteration — merge-base hash, pin, blind state, subscriptions, inbox arrivals.
tags: []
sources: []
created: 2026-07-30T23:12:25Z
updated: 2026-07-30T23:12:25Z
---

# isolation_baseline

Recorded from command output at each PREPARE; the report's independence
section is filled from here.

## Baseline (iteration 73.1, first iteration)

- merge-base HEAD main.collatz.g1: `73184abac139bc17170eb233fae1fc499986b086`
  (equals the seed pin — every later iteration re-runs and compares the
  literal hash).
- EXECUTE-time recheck found the merge-base moved to
  `feb09986867711b084c04919f66299d232593df0`. The cause is the
  pre-adjudicated outward-integration case: this hash is still this node's
  unchanged `HEAD`, its sole parent is the pin, its diff from the pin adds
  only `.fractal/main.collatz.g1.verify_regrade_wave/`, and it became an
  ancestor of `main.collatz.g1` when the parent merged this node seed. No
  parent commit entered the verifier branch, so the blind remains valid.
- pin resolves: `git cat-file -e 73184abac139bc17170eb233fae1fc499986b086`
  exit 0.
- worktree committed-clean: `git status` clean, no MERGE_HEAD, no conflict
  markers; `git log --merges main.collatz.g1..HEAD` printed nothing.
- subscription table: two auto-wired subs found at 73.1 (sub_id 241 outbox,
  242 public, both target `main.collatz.g1`, created 2026-07-30T23:12:26Z);
  both UNSUBSCRIBED before any feed read; `fractal radio subs` now EMPTY.
  Inbox at that moment: 0 unread, 0 total — nothing consumed.
- artifact extraction: `git archive 73184abac139bc17170eb233fae1fc499986b086`
  of the NODE.md-named paths into node `tmp/pin/` (65 files, exit 0) — all
  subject reads go through `tmp/pin`, never any working tree.

## Inbox arrivals (UUIDs only; seal holds until the verdict is filed)

- (none as of 73.1)

***
