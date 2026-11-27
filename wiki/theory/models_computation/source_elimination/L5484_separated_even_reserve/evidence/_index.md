---
name: theory/models_computation/source_elimination/L5484_separated_even_reserve/evidence
desc: "Exact smaller-source comparisons, a broader-grammar counterexample, signed boundaries and native control cycles."
tags: []
sources: []
created: 2026-10-26T22:55:00Z
updated: 2026-10-26T22:56:45Z
---

# theory/models_computation/source_elimination/L5484_separated_even_reserve/evidence

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|..]]

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L5484_separated_even_reserve/evidence/main.py
```

The default check processes all positive sources through 1,000,000.
For each odd source it checks every literal prefix before the first even
letter with fewer than two preceding consecutive odd letters, including
clock zero. At each target it compares every smaller source through the
original odd allowance q+v3(n), without an inverse-clock cutoff.

The finite incoming-path table stores the smallest odd count seen at each
meeting. A path ends only when an earlier, smaller source has reached the
same meeting with no more odd steps, or at the actual 1,2 cycle. The former
comparison persists along the shared future. Induction in the processed
source therefore justifies discarding the dominated tail. A nonterminal
cycle or a safety-cap event raises an error, not a successful result.

The checker also replays four exact lifts of the no-EE counterexample,
its greedy reference path, expanding prefixes, unequal-time multiplier,
original-weight signed boundary, and the four complete native control
cycles. All arithmetic is integral or rational and uses checks that remain
active under Python optimization. The infinite ranges and all-clock theorem are
proved in the [owning proof](../_proof.md); this finite comparison is
counterexample testing, not a coverage or independent-review warrant.
