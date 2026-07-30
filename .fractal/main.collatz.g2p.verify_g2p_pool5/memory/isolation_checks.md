---
name: isolation_checks
title: Isolation checks
desc: Frozen-input, branch, radio, and subscription controls for the verifier.
tags: []
sources: []
created: 2026-07-30T23:00:03Z
updated: 2026-07-30T23:00:03Z
---

# Isolation checks

Re-run these checks before each adjudication.  A deviation not explained by the
standing outward-merge exception is an isolation breach.

## Frozen baseline

- **Original merge-base.** `git merge-base HEAD main.collatz.g2p` printed
  `8ee55f1541b24c237907c71b685b8a01ad9d845a`, identical to the pin.  The
  parent later acquired this node's seed-init commit through an outward merge;
  the report records the permitted re-based merge-base and cause probes.
- **Committed surface.** Before verifier artifacts were authored,
  `git status` printed clean; there was no `.git/MERGE_HEAD`, and
  `git log --merges main.collatz.g2p..HEAD` printed no commit.
- **Pin.** `git cat-file -e
  8ee55f1541b24c237907c71b685b8a01ad9d845a^{commit}` succeeds.
- **Frozen artifact.** `git archive 8ee55f1541b24c237907c71b685b8a01ad9d845a`
  supplied the lead/evidence tree and the L571/L302 directories under
  `tmp/pin_8ee55f15/`.  Target working-tree bytes are never read.
- **Subscriptions.** Two auto-wired parent subscriptions were removed before
  any feed read.  The subscription table is empty.
- **Inbox.** The metadata table is empty, so there are no UUIDs to log.  No
  body or feed has been read; only a parent KILL/STOP directive may break the
  seal.
- **Seed.** `grep -rn '{{' steps/` prints no unresolved template token.

## Current re-check

All four checks remain green: before the current seed artifacts were authored,
the worktree was committed-clean; there is no `MERGE_HEAD` or merge commit on
the branch; the merge-base is
`1ae4838ccfa078a325330a765e663cd1e7a69eb1`, identical to the sanctioned
re-based record; the pin resolves and the `tmp/pin_8ee55f15/` extraction is on
disk; subscriptions are empty; the inbox has no messages or UUIDs.
