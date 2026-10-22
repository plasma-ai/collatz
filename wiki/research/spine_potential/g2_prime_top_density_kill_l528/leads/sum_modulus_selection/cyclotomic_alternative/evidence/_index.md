---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/evidence
title: Cyclotomic alternative checks
desc: |
  Exact replay of one seven-period qualifying window, its cyclotomic
  recurrence, degree obstruction to a six-binomial cover, complementary
  integral escape, and coprime denominators in a proper evaluation
  hyperplane. No general selection implication is checked.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T16:46:19Z
---

# Cyclotomic alternative checks

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/evidence/main.py|main.py]]: ...

***

**Standing.** Author checks by Plasma AI. The mathematical owner proves
the general cyclotomic estimate and its conditional positive-realizer
composition. This finite replay neither proves an inverse-structure
theorem nor establishes an unbounded family of selectors.

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/evidence/main.py
```

The full run and `--quick` have the same coverage. Expected runtime
is about a minute. Exact integer, rational and prime-field arithmetic uses
python-flint on one thread and Python's standard library. The
repository's `tools.Checker` supplies failure reporting, which stays
active under `python -O`. No file is written by the checker.

`assets/seven_periods.json` retains the exact seven sign periods,
the complete input prefix, the recurrence G and numerator H,
the primitive complementary pair (R,P), and the finite rank and
signed-run data to be recomputed. The period patterns were selected
in a bounded exploratory construction. Replay uses their literal
coefficients, with no random seed or cached success as evidence.
R was proposed by rational polynomial inversion; replay verifies its
order, primitivity, escape and determinant identity directly.

The only local mathematical helper is the unchanged sibling
`primitive_order_basis/evidence/util/primitive.py`. The checker
uses its signed-run scan, Berlekamp--Massey profile and finite-field
rank routines. It independently checks recurrence existence and
minimality at the two jump prefixes and directly checks the full
matrix and its ones-row augmentation.

The remaining groups check the exact cyclotomic factorization and
its norms, the rational constants of the general estimate, the
six-binomial degree obstruction for this G, the evident
seven-binomial multiple, and the two pairs spanning a proper
rational evaluation hyperplane despite coprime denominators.
The latter pair's large height is reported explicitly; it is
not a short-vector counterexample.

Corruptions of the recurrence, complementary vector, factor-count
budget and evaluation pair must fail. The constant-source control
keeps positive-realizer exclusion separate from irrationality.
No fixed-height lower bound on all escaping vectors is asserted,
and no exhaustive search for arbitrary bounded-weight multiples
is claimed.
