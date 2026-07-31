---
name: isolation
desc: PREPARE isolation baseline and per-iteration check results (the blind's ledger).
tags: []
sources: []
created: 2026-07-31T00:00:00Z
updated: 2026-07-31T00:00:00Z
---

# isolation

Baseline recorded at iteration 95.1 (first iteration). Every later PREPARE
re-runs the four checks and compares against these literal values.

## Merge-base baseline (invariant hash)

```
$ git merge-base HEAD main.collatz
5b452fa9fb5e61463189df82519fdd0ab2ec0603
```

The merge-base equals the freeze pin itself.

## Iteration 95.1 check results

1. **Committed-clean / no merge**: `git status` — on branch
   `main.collatz.verify_l393_fidelity`, nothing to commit, only the node's own
   untracked dir `.fractal/main.collatz.verify_l393_fidelity/` (present since
   commissioning); no `MERGE_HEAD`; `git log --merges main.collatz..HEAD`
   printed nothing.
2. **Base unmoved**: baseline recorded above (first iteration).
3. **Seed pins intact**: `git cat-file -e 5b452fa9fb5e61463189df82519fdd0ab2ec0603`
   exits 0; `git cat-file -e d058271760b9f342a0d1643258633452f47d7818` exits 0;
   `git archive 5b452fa9… math/lemmas.md | tar -t` lists the file;
   `git archive d0582717… .fractal/main.collatz.kernel/staged/l393 | tar -t`
   lists exactly README.md, SHA256SUMS, l393_ab_correspondence.md.
4. **Subscription table**: two auto-wired subscriptions to `main.collatz`
   (public sub_id=308, outbox sub_id=307, both created 2026-07-31T07:36:48Z at
   node init) found and unsubscribed at iteration 95.1 before any feed read —
   no `radio read --feed` or feed listing was ever run by this node, so no
   message was consumed through them. `fractal radio subs` now prints an empty
   table (header only).

## Inbox log (sealed — arrivals logged by UUID, never read)

- Iteration 95.1: `fractal radio messages` → 0 unread, 0 total. No arrivals.

## Budget readback

`config.json`: `max_cost: 150.0`, `reserve_budget: 15.0`, `step_timeout: 90m`
— matches the seed's $150 cap; harness shows $135 spendable (cap minus
reserve).
