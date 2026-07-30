---
name: isolation
desc: PREPARE isolation baseline — merge-base, pin, blind-check results per iteration.
tags: []
sources: []
created: 2026-07-30T00:29:58Z
updated: 2026-07-30T00:29:58Z
---

# isolation

Baseline recorded on the first iteration (28.1); every later PREPARE re-runs
the four checks and compares against these literal values.

- **Merge-base (invariant)**: `git merge-base HEAD main.collatz` →
  `ca13c57aa1c3b65100c36ed2eceef9ca7cc44181` — identical to the seed's pinned
  freeze commit; HEAD at record time was the same hash (zero own commits).
- **Pinned commit resolves**: `git cat-file -e ca13c57aa1c3b65100c36ed2eceef9ca7cc44181`
  → exit 0.
- **Committed-clean / no-merge**: `git status --porcelain` shows only the
  untracked node scaffold `.fractal/main.collatz.verify_seam_chain/`; no
  `MERGE_HEAD`; `git log --merges main.collatz..HEAD` prints nothing.
- **Subscriptions**: two auto-wired rows (main.collatz public, main.collatz
  outbox, both created 2026-07-30T00:24:35Z) found on 28.1 and removed before
  any body was read; `fractal radio subs` now prints an empty table. The
  removal-time `feed --all` metadata listing displayed subject lines only
  (parent outbox one-liners from earlier root iterations and a different,
  already-closed verify docket) — logged for the Independence section; none
  carried any expectation about this docket's two lots.
- **Inbox at 28.1**: 0 unread, 0 total — no arrivals to log.

## 28.2 re-check (all four green, baseline unmoved)

- **Merge-base**: `git merge-base HEAD main.collatz` →
  `ca13c57aa1c3b65100c36ed2eceef9ca7cc44181` — literal match with the 28.1
  baseline; HEAD is now `98ea4622` (this node's own 28.1 commit only), so the
  base is unmoved and nothing upstream entered.
- **Pinned commit resolves**: `git cat-file -e ca13c57a...` → exit 0.
- **Committed-clean / no-merge**: `git status` → "nothing to commit, working
  tree clean" (28.1 committed the node scaffold); no `MERGE_HEAD`;
  `git log --merges main.collatz..HEAD` prints nothing.
- **Subscriptions**: `fractal radio subs` → empty table (header only).
- **Inbox at 28.2**: 0 unread, 0 total — no arrivals to log.
- **Seed integrity**: `grep -rn '{{' steps/` → zero matches (exit 1).

***
