---
name: prepare_isolation
title: PREPARE isolation record (blind checks, first recorded iteration 69.1)
desc: ...
tags: []
sources: []
created: 2026-07-30T22:35:08Z
updated: 2026-07-30T22:35:08Z
---

# PREPARE isolation record (blind checks, first recorded iteration 69.1)

Recorded from command output on iteration 69.1. Later iterations re-run and
compare against these literal values; a mismatch is drift (fail-loud, radio
commissioner), except a moved merge-base pre-adjudicated per the standing
decision (outward integration of own commits, established by own probes).

- **Committed-clean / no-merge:** `git status` — branch
  `main.collatz.verify_kill_spotaudit`, nothing to commit; only untracked
  `.fractal/main.collatz.verify_kill_spotaudit/` (this node's own directory,
  pre-first-commit). No `MERGE_HEAD`. `git log --merges main.collatz..HEAD`
  printed nothing.
- **Merge-base (invariant hash):** `git merge-base HEAD main.collatz` →
  `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`
- **Seed pin:** `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498`
  exits 0 (pin resolves); `git archive 363fde285d4b853069cfe1c820ea5d7b50278498`
  extracts (tar listing begins `.fractal/`, `.fractal/main.collatz.g0.corner_statement_repairs/...`).
  All frozen-artifact reads go through committed bytes at each docket's own
  recorded pin (`git show <pin>:<path>`), never a working tree.
- **Subscriptions:** table had 2 auto-wired rows (main.collatz public + outbox,
  created at node creation 2026-07-30T21:54:41Z). Inbox showed `0 unread
  (0 total)`; the feed was never listed or read, so no message was consumed
  through them. `fractal radio unsub --node=main.collatz` → "Removed 2
  subscriptions."; `fractal radio subs` now prints an empty table.
- **Inbox seal:** 0 messages total — nothing to log by UUID this iteration.
- **Budget read-back from config.json:** max_cost 100.0, max_iter_cost 50.0,
  reserve_budget 10.0, step_timeout 90m.
