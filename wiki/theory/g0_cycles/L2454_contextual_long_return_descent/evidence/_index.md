---
name: theory/g0_cycles/L2454_contextual_long_return_descent/evidence
desc: "Exact unbounded-loop identities, all cyclic grammar contexts and exit pairs, ordinary vertices and failed-extension controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2454_contextual_long_return_descent/evidence

[[theory/g0_cycles/L2454_contextual_long_return_descent/_index|..]]

[[theory/g0_cycles/L2454_contextual_long_return_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2454_contextual_long_return_descent/evidence/main.py
```

The shared helper at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/context_folds.py`
checks every boundary and interior affine row, ordinary inserted
vertices, all allowed three- and four-macro contexts, and every
composable exit-certificate pair. The fixed P loop proves the
unbounded j range; checks at j=100 are only supplementary. Exact
positive rational cycles include adjacent unequal return lengths
and the failure of minimum monotonicity. Both proposed missing
entries and all four comparison-map cycles are replayed.
Default and quick have identical scope and take a few seconds.
