---
name: isolation_log
desc: Per-iteration isolation check results (PREPARE blind-guard record).
tags: []
sources: []
created: 2026-07-31T16:11:26Z
updated: 2026-07-31T16:41:13Z
---

# isolation_log

Recorded from command output each PREPARE. The four checks feed the report's
Independence section verbatim.

## Baseline (iteration 1, PREPARE, 2026-07-31T16:11Z)

1. **Committed-clean / no merge**: `git status --porcelain` printed only
   `?? .fractal/main.collatz.g2p.verify_yah_stage_b/` — this node's own
   untracked seed directory (spawner-written, committed at first COMMIT per
   the fractal exception); no tracked-file edits, no conflict markers.
   No `MERGE_HEAD` in `.git`. `git log --merges main.collatz.g2p..HEAD`
   printed nothing.
2. **Merge-base baseline (compare literal hash every later iteration)**:
   `git merge-base HEAD main.collatz.g2p` =
   `612956f914b9df5efccc34c33508f15a4df57634`
3. **Pin resolves**: `git cat-file -e a03277ade1b38b89edc7461f06bce916bc1067aa`
   exit 0. Artifact extracted from committed bytes only:
   `git archive a03277ade1b38b89e... -- math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates`
   into node `tmp/frozen/` — **36 files**, matching the mission's stated count.
4. **Subscription table**: NOT empty at spawn — two auto-wired subs to
   `main.collatz.g2p` (`public` sub_id 372, `outbox` sub_id 371, both created
   2026-07-31T16:05:26Z at node init). Both unsubscribed at PREPARE 1 before
   any body was read; `fractal radio subs` now prints an empty table.
   Exposure note (honest record): one `fractal radio feed` metadata listing
   (subject lines only, parent outbox progress lines, no bodies, nothing
   read/marked) occurred during the unsubscribe check.

**Inbox UUID log** (sealed; metadata listing only):

- Iteration 1: inbox empty — 0 unread, 0 total. No UUIDs to log.

Seed integrity: `grep -rn '{{' steps/` printed nothing (exit 1) — no unfilled
slots.

## Iteration 112.2 (PREPARE, 2026-07-31T16:55Z)

1. **Committed-clean / no merge**: `git status --porcelain` printed nothing
   (fully clean — the seed directory was committed at iteration 1's COMMIT).
   No `MERGE_HEAD` in `.git`. `git log --merges main.collatz.g2p..HEAD`
   printed nothing.
2. **Merge-base**: `git merge-base HEAD main.collatz.g2p` =
   `612956f914b9df5efccc34c33508f15a4df57634` — literal match with the
   iteration-1 baseline; base unmoved.
3. **Pin resolves**: `git cat-file -e a03277ade1b38b89edc7461f06bce916bc1067aa`
   exit 0. `tmp/frozen/` extraction intact — 36 files, unchanged.
4. **Subscription table**: `fractal radio subs` prints an empty table.

**Inbox UUID log**: iteration 112.2 — inbox empty (0 unread, 0 total). No
UUIDs to log.

Seed integrity (112.2): `grep -rn '{{' steps/` printed nothing (exit 1).
