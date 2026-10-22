---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence
desc: |
  Exact integral separation, small-span minor selection, finite-difference
  identities and full-contact punctured-period rows. All inputs are
  explicit formulas or fixed coefficient tuples in the checker.
tags: []
sources: []
created: 2026-10-21T04:51:25Z
updated: 2026-10-21T05:00:02Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|small-span
price]], its exact two-row failure control, the finite-difference
identities and the punctured-period construction. Run from the
repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence/main.py
```

Default and --quick have the same fixed domain and finish within
one minute on one thread. The program writes no files, reads no
cached success and performs no word search. Its complete local
implementation and exact inputs are in main.py. Runtime imports
are Python's standard library and tools.Checker and
tools.evidence_parser with ordinary package initialization.
No discovery solver, lattice reduction or third-party symbolic
algebra package is needed by the checker.

## Exact scope

The two integral-zero rows are encoded as integer coefficient
tuples. The checker verifies their order-11 contact, nonzero
formal determinant, pairwise polynomial gcds, integral values,
and the positive integral weights on the Bernstein basis. A
height-two row for the same word confirms that the separator
does not apply to the whole contact kernel. A coefficient
mutation must break contact.

Three specified spans, of dimensions one, two and three, check
the cofactor construction and its actual integer-height bound.
The two-dimensional feasible control mixes the good row with
one integral-zero row; it is distinct from the infeasible pair.
These controls test the formula and orientation, not all spans.
The general proof is on the owning page.

The matrix identity is checked at every index for the same
11-coefficient input. Newton's identity is checked throughout
its finite index triangle for one specified linear functional.
The exact Mobius substitution preserves each of the three
rows' contact. Three fixed periodic words check the repeated-block
binomial construction. None of these is a feasibility
census or proof of uniform binary coverage.

For the punctured-period family the fixed parameters are
h=2,...,12,32,64. Each word is regenerated from its bits and
each row from the displayed formula. The checks cover contact
through 8h, both degree statements, the integer-height bound,
nonnegative Bernstein coordinates at denominator and row
degree, and every final truncation by zero through seven
coefficients for which the row degree remains below contact.
Actual q values at depths 6 and 17 check the relative-width
inequality. Removing the puncture must break this row's contact.

The unbounded construction and small-span price are proved in
prose. The finite checks confer no independent tier and prove
no uniformly feasible short span, no arbitrary-word supplier,
and no solution of L527.
