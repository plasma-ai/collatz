---
name: isolation
desc: PREPARE isolation-check ledger — the blind's record across iterations.
tags: []
sources: []
created: 2026-07-30T06:21:55Z
updated: 2026-07-30T06:21:55Z
---

# isolation

Per-iteration isolation checks, each read from command output. These four
results feed the report's independence section verbatim.

## Iteration 40.1 (2026-07-30T06:21:55Z)

1. **Committed-clean / no merge.** `git status`: clean — only untracked
   `.fractal/main.collatz.g0.verify_corner_pool3/` (the node's own scaffold);
   no `MERGE_HEAD` (`ls .git/MERGE_HEAD` → nothing); no conflict markers.
   `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base (first-iteration record).**
   `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` (== `git rev-parse HEAD`).
   Every later iteration compares against this literal hash.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. **PIN DISCREPANCY (parked, radioed):** the PREPARE profile's
   pin literal `2d3af2e8` is a 2026-07-29 merge commit, an ancestor of HEAD,
   whose docket dirs L573/L574/L575 are PRE-REPAIR
   (`git diff --stat 2d3af2e8 cc80536b -- <four docket dirs>` shows 22 files
   changed; L618 identical). NODE.md names the frozen artifact as
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` three times, it equals HEAD and
   the merge-base, and every audit brief matches its content (repairs in
   place; stale `classes.tsv` blob present). Resolution: judge `cc80536b` via
   `git archive cc80536bce517002b68f5ef7319a0ccdbaa940da`; discrepancy radioed
   to the commissioning parent at priority 7 (send only; inbox stays sealed —
   KILL/STOP from the parent overrides).
4. **Subscriptions.** `fractal radio subs` found two auto-wired rows
   (main.collatz.g0 public + outbox, created at node setup
   2026-07-30T06:15:06Z); inbox at check time: 0 total, no feed reads, so
   nothing consumed. Both removed (`fractal radio unsub`); table now prints
   empty. Check: not contamination — subs never consumed a message.

Inbox arrivals to log for the independence section: none (0 total).

***
