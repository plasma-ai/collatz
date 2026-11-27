---
name: theory/models_computation/L1005_integer_lift_potential_obstruction/evidence
title: "Exact integer-lift evidence"
desc: "Finite rational lift sums, independently reindexed operators, and actual direct, reciprocal and completed-reciprocal paths."
tags: []
sources: []
created: 2026-10-25T00:40:01Z
updated: 2026-10-25T00:40:01Z
---

# Exact integer-lift evidence

[[theory/models_computation/L1005_integer_lift_potential_obstruction/_index|..]]

[[theory/models_computation/L1005_integer_lift_potential_obstruction/evidence/main.py|main.py]]: ...

***

This entry point supports the finite examples in
[[theory/models_computation/L1005_integer_lift_potential_obstruction/_index|the arithmetic-potential obstruction]].
All integer operations and comparisons use Python integers and Fraction.
There is no floating-point trigonometry and no imported numerical input.
Both ordinary and quick modes run the complete finite domain, normally
within a minute. From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1005_integer_lift_potential_obstruction/evidence/main.py

The same command with `python -O` retains every obligation: the local
check function raises explicitly, and the shared Checker propagates a
failure by a nonzero exit status.

The checked domains and limitations are:

- For sigma=2,tau=1, conductors N=1 through 6 and primitive centered
  |r|<=min(3^N//2,75), the lift sum truncated to -64<=k<=64 lies
  between its central term and the analytic bound 20/|r|. Negation is
  checked on the same domain. These are lower partial sums, never an
  asserted enclosure or replacement for the infinite sum.
- The phase-free operator reindexing is checked by independent integer
  enumerations with the common cutoff |x|<=513, N=3 through 7,
  r in {1,2,-1,4,-7}, and paired-height cutoffs 2,3,5,8.
  The numerator cutoff on the second enumeration corresponds to
  |y|<=floor(513/2^b) on the first.
- Genuine all-two paths are computed for block lengths m=1 through 6.
  Put t=2^(2m-1), h=1+t*max(1,ceil(80/t)) and
  D=floor(log_2 sqrt(3^h))-2m-4. Integer square root and bit length
  construct D exactly. Both direct and reciprocal successors, their
  primitivity, centering and rational row-ratio lower bounds are
  checked; every displayed lower bound exceeds one. The exact inputs
  are specified by these formulas and reconstructed on every run.
- At each reciprocal witness, all lower-conductor projections are
  checked for the reciprocal-completion argument at w=1/4,1/2,3/4.
  The exact rational completion upper bound gives a row-ratio lower
  bound exceeding one. This does not certify other parameters by
  finite sampling; their proofs are analytic.
- The omitted old-conductor class is checked explicitly. Negated paths
  and the direct-return identity at bases 3,5,7 and h=12 through 29
  check the stated control scope.

The driver regenerates complete rational witness rows under ignored
`output/results.json`. No cached output is read. Convergence, arbitrary
fixed block lengths and parameters, and the coherent-corridor ceiling
are supplied by the proof. The checks are author evidence, not an
independent mathematical audit or a positive-integer orbit argument.
