---
name: isolation
title: isolation
desc: Recorded isolation-check facts: merge-base, pin, clean-tree, subscriptions, inbox seal.
tags: []
sources: []
created: 2026-07-30T19:08:56Z
updated: 2026-07-30T19:08:56Z
---

# isolation

The blind's recorded facts, each read from command output. PREPARE re-checks
these every iteration; any deviation is an isolation breach (fail loud, radio
commissioner, no verification work over it).

- **Recorded merge-base** (invariant; compare literal hashes every iteration):
  `git merge-base HEAD main.collatz` =
  `363fde285d4b853069cfe1c820ea5d7b50278498` — equals the pinned freeze
  commit, as expected on commissioning.
- **Pinned freeze commit**: `363fde285d4b853069cfe1c820ea5d7b50278498` on
  branch `main.collatz`; resolves via `git cat-file -e` (exit 0). All lot
  reads via `git show <pin>:<path>` or `git archive --format=tar <pin> <path>`
  (extraction verified: lot file listing printed, pipeline exit 0).
- **Committed-clean**: `git status` shows only the untracked node directory
  `.fractal/main.collatz.verify_l568_coset/` (own scaffolding, present at
  commissioning per the seed's git snapshot); no MERGE_HEAD file; no conflict
  markers; `git log --merges main.collatz..HEAD` prints nothing.
- **Subscriptions**: two auto-wired subs to `main.collatz` (public sub_id 194,
  outbox sub_id 193) found on first PREPARE and removed via
  `fractal radio unsub --node=main.collatz --channel=...`; table now empty
  (`fractal radio subs` prints header only). No feed read ever ran, so no
  messages were consumed through them — no contamination.
- **Inbox**: sealed; 0 unread, 0 total at first PREPARE. Arrivals are logged
  by UUID in tmp/prepare_notes.md for the report's Independence section;
  only KILL/STOP from `main.collatz` may be read.
- **Budget read-back from config.json**: max_cost 150.0, max_iter_cost 60.0,
  reserve_budget 15.0, step_timeout 90m — matches seed.
- **Seed integrity**: `grep -rn '{{' steps/` prints nothing (no unfilled
  slots).
