---
name: research/spine_potential/adjacent_pair_trace/annular_payment/evidence
desc: "Exact residual rows, finite-cell floors with full tails, signed congruence collection, and periodic controls for the annular payment argument."
tags: []
sources: []
created: 2026-10-24T18:54:49Z
updated: 2026-10-24T21:03:34Z
---

# research/spine_potential/adjacent_pair_trace/annular_payment/evidence

[[research/spine_potential/adjacent_pair_trace/annular_payment/_index|..]]

[[research/spine_potential/adjacent_pair_trace/annular_payment/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) recomputes the finite identities and
counterexamples used in the
[[research/spine_potential/adjacent_pair_trace/annular_payment/_index|annular-payment argument]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/adjacent_pair_trace/annular_payment/evidence/main.py
```

The default runs every obligation, also under `python -O`, in a few seconds.
It uses Python integers, exact rational arithmetic, and the shared `tools`
checker; no external solver, private input, randomness or cached result is
needed. A failed obligation exits nonzero. Disposable output is written to
`output/results.json` and is not evidence of a subsequent successful run.

The checked domains are:

- The four residual rows for `1<=z<=10000`, and the first residual or
  merge for every even original start from 2 through 4096.
- All original dyadic annuli `N=2^k`, `0<=k<=10`, at times from 0
  through 20, checking their affine prefixes, congruence counts,
  coincident-pole case, exact floor discrepancy and infinite reference tail.
- The stated short centered-drift counterexamples, and complete signed
  cross-time collection at `N=16,H=3` and `N=16,H=33`, including the
  remaining terminal tail and charges before and after node collection.
- Pole motion, reset recurrence and packet identities for adjacent starts
  from 1 through 64 and times through 40, for offsets 1 and 5; the
  offset-one positive cross-run witness; and the offset-five paired cycle
  and its closed formulas for `0<=m<=24`.
- The same seed congruence at 35 actual prefixes, evaluation-lattice
  bases in degrees 1, 2 and 5, the four independent seed-7 zero
  polynomials, 75 lift checks for ideal powers 1 through 3, and three
  normalized rational-prefix controls. These support the analytic
  [seed-arithmetic argument](../seed_arithmetic.md); the all-degree
  lattice statements do not rest on the finite sample.

The infinite periodic-control conclusion follows from the checked literal
cycle and the algebra in the argument, not extrapolation from the tested
values of `m`. The original-integer all-time upper bound is not checked or
claimed. These are author-context finite checks, with no independent tier.
