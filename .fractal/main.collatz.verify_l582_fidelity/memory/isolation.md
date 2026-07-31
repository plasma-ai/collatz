---
name: isolation
desc: Isolation baseline for the L582 fidelity audit — merge-base, pin, blind checks.
tags: []
sources: []
created: 2026-07-31T08:00:00Z
updated: 2026-07-31T08:00:00Z
---

# isolation

Isolation baseline, recorded at iteration 94.1 PREPARE from command output.

- **Merge-base (invariant across iterations):**
  `git merge-base HEAD main.collatz` →
  `5b452fa9fb5e61463189df82519fdd0ab2ec0603`.
  Every later PREPARE re-runs and compares literal hashes; a moved base is
  drift unless the pre-adjudication term applies (own commits integrated
  outward, nothing upstream entered).
- **Pinned freeze commit:** `5b452fa9fb5e61463189df82519fdd0ab2ec0603`
  resolves (`git cat-file -e` exit 0). HEAD at first iteration is exactly the
  pin. All artifact reads go through `git archive` of the pin, never a
  working tree.
- **Committed-clean:** `git status` shows only this node's own untracked
  `.fractal/main.collatz.verify_l582_fidelity/` directory; no uncommitted
  edits, no `MERGE_HEAD`, and `git log --merges main.collatz..HEAD` prints
  nothing.
- **Subscriptions:** two auto-wired rows found at first PREPARE
  (main.collatz/public sub_id 304, main.collatz/outbox sub_id 303, both
  created 2026-07-31T07:36:40Z); inbox showed 0 total messages so nothing was
  consumed through them; both unsubscribed; `fractal radio subs` now prints
  an empty table.
- **Inbox seal:** 0 unread, 0 total at first PREPARE; no KILL/STOP. Seal
  holds until the verdict is filed; arrivals are logged by UUID in
  prepare notes.
- **Seed integrity:** `grep -rn '{{' steps/` printed nothing (exit 1).

***
