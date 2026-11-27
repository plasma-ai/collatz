---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence
desc: Exact reconstruction of anchored packing separation, ordered rank inversions, fixed-depth shadows, growing-depth tests and literal controls.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

The driver uses the repository Python environment and integer or rational
arithmetic throughout. Its seven reported groups cover native graph
embedding at eight scales, all pairs and anchored counts of six words,
two ordered inversions, a full $15601$-vertex ordered assignment and
its row defects, eleven height-budget tests plus 75 bridge words, and
ten literal controls, and the ancillary context-complexity and finite
first-contraction tests. Failed checks return nonzero even under `-O`.
No optimizer, search score or cached output is a premise. Runtime is
on the order of seconds to a minute, depending on the host.

`assets/packing_words.json` retains six words selected by a bounded
composition search. `assets/bridge_words.json` retains 75 distinct
words selected from two overlapping bridge searches. The bridges were
constructed from a positive ordinary prefix, positive inverse path,
an exponent-one buffer and an expanding binary middle. Their selection
scores are irrelevant to verification; the retained words are the
complete inputs to each claimed finite rejection. The driver validates
their lengths and exponent sums, reconstructs their distinct positive
literal rational cycles and reruns every stated decision.

The three older words are read by repository-relative path from
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets/closure_words.json`.
The two-run witnesses are regenerated from their displayed run lengths.
Their large selected integer lists are regenerated and discarded.
The shared exact residue and affine routines come from
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/util/closure_checks.py`;
the finite graph routine comes from the `unit_cuts` evidence under
`rank_lifts/mixed_residual_area/cyclic_intervals/`. These are ordinary
retained source paths, not external or disposable inputs.

The ancillary checker constructs a deterministic Euler circuit in the
binary width-eleven graph whose edges have weights six or seven, together
with the rotation orbit of `00011111111`. It also reads the binary
word at `wiki/theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence/assets/irregular.json`
and checks every odd start from 3 through 199999 at its first strict
homogeneous contraction, with a 1000-step failure guard.

The evidence checks computational clauses of L2621--L2624 and tests
the open L2625 supplier. It does not prove the infinite fixed-depth
theorem by sampling, does not prove L2625 or L526, and awards no
independent verification tier. The complete mathematical arguments
and their quantifiers are on the associated claim pages.
