---
name: memory
desc: ...
tags: []
sources: []
created: 2026-07-30T06:03:29Z
updated: 2026-07-30T06:46:03Z
---

# memory

[[audits|audits]]: The attached AUDIT seat's verdict ledger: one entry per iteration,
model stamp, timestamp, central product, verdict, and the
audited-state fingerprint.

***

## Isolation baseline (recorded iteration 39.1, PREPARE)

- Merge-base `HEAD` vs `main.collatz` (first-iteration record, compare literal
  hash every later iteration): `a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`
- Pinned commit resolves (`git cat-file -e a4704788ed8a73ab7c6cef0aa2532ca27a86d24e`): OK
- HEAD at first iteration: `a4704788ed8a73ab7c6cef0aa2532ca27a86d24e` (branch starts on the pin)
- Committed-clean at 39.1: yes — only untracked `.fractal/main.collatz.verify_l393a/`
  (this node's own scaffold); no `MERGE_HEAD` (`git rev-parse -q --verify MERGE_HEAD` exit 1);
  `git log --merges main.collatz..HEAD` empty
- Inbox at 39.1: 0 unread, 0 total — no arrivals to log; seal intact
- Subscriptions: two auto-wired subs found at 39.1 (`main.collatz` public + outbox,
  sub_ids 124/123, created 2026-07-30T06:03:30Z); neither had consumed any message
  (inbox 0 total, feed never read); both unsubscribed at 39.1 PREPARE; table now empty
- Frozen artifact extraction: `git archive a4704788... math/g2_divergence/L393_exact_factorization`
  extracts clean to `/tmp/l393a_frozen` (8 files: `_index.md`, `_proof.md`, `doors/`,
  `evidence/_index.md`, `evidence/main.py`, `leads/`)
- Budget armed: `config.json` `max_cost` 150.0, `reserve_budget` 15.0, `step_timeout` 2h —
  matches seed
