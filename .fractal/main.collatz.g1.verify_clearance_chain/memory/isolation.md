---
name: isolation
desc: Isolation-blind record for the verify steward — merge-base, pin, and per-iteration check results.
tags: []
sources: []
created: 2026-07-29T18:00:00Z
updated: 2026-07-29T18:00:00Z
---

# isolation

Recorded merge-base (first iteration, 14.1), from
`git merge-base HEAD main.collatz.g1`:

```
a5e5451d0d6605183beb2ce10b43ca6afa5ae0de
```

This equals the frozen artifact's pinned commit — the branch sits exactly on
the freeze. Every later iteration re-runs the command and compares the literal
hash against this record; a moved base is upstream integration (drift), a
fail-loud stop unless the pre-adjudicated cause (outward integration of this
node's own commits, nothing upstream entered, blind checks green) is
established by this node's own probes.

## Iteration 14.1 check results (read from command output)

- Committed-clean: `git status` -> "nothing to commit, working tree clean";
  no `MERGE_HEAD`; `git log --merges main.collatz.g1..HEAD` printed nothing.
- Merge-base: `a5e5451d0d6605183beb2ce10b43ca6afa5ae0de` (recorded above).
- Pin resolves: `git cat-file -e a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`
  exit 0; artifact reads go through `git archive` of that commit only.
- Subscription table EMPTY: `fractal radio subs` printed the CSV header only
  (no rows); nothing auto-wired, nothing to unsubscribe.
- Inbox: 0 unread, 0 total — no arrivals; no UUIDs to log yet. Seal holds.
- Seed integrity: `grep -rn '{{' .../steps/` printed nothing (exit 1).

***
