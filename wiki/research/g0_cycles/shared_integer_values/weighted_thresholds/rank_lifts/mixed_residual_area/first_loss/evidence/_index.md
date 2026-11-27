---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence
desc: Exact replay of the terminal word box, dependence branches, congruent offset witnesses and two bounded primitive-content tests.
tags: []
sources: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T21:11:50Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence/main.py
```

The standard-library helpers use integer and Fraction arithmetic and resolve
the retained full-incidence ledger from their own location. The entry point
uses tools.Checker and evidence_parser. All words, seed bounds and exact
witnesses are retained in code. Nothing reads cached output. Disposable JSON
reports go to ignored output/. The complete replay normally takes a few
minutes and less than 4 GiB; there is no quick mode or Lean dependency.

- The terminal helper reconstructs 17 retained sources, including eight
  literal controls, and every word with 1<=K<=8, 1<=e_i<=4 up to rotation.
  For each multiplier/sign pair (3,1),(3,-1),(5,1),(5,-1), it tests the
  positive distinct integer closures and all nonzero dyadic states whose
  digits lie in 0,...,5. Counts and displayed terminal totals are checked.
- The dependence helper tests the retained sources and all 392 bounded unit
  sources above one at d=1,2,...,512 in dyadic progression. Its 101 surviving
  states split as 40 independent, 57 zero and four noncentral. It verifies
  the formulas and divisibility and reconstructs the offset-1225 witness.
- The equal-profile helper tests all 392 sources at 65 dyadic scales through
  2^64. All six profile equalities have negative Perron deficit, enclosed by
  exact 100-step rational root bisection, and fail a floor. Unresolved signs
  fail explicitly. The minimum-above-forcing control is reconstructed from
  the first such source, and its displayed literal values are checked.
- The primitive-clearing helper tests all 11,333 positive distinct
  nonintegral unit closures of lengths two through eight, exponents one
  through four, using each primitive integer offset-q clearing. It checks
  all dyadic d with 6d<=max(a), which contains every nonzero central state.
  The reported central and unit-congruent counts are checked separately.
- The offset helper follows odd seeds 1,...,2001 for c=25,49,...,601.
  All traversed paths have a 3000-step and 256-bit guard. It reconstructs
  110 primitive cycles, two above their forcing, and five eligible
  unit-congruent states. A central counterexample or any reached guard fails
  the stated finite observation explicitly. Reachability from these seeds
  is the domain; no exhaustive map-level classification is claimed.

The checks remain active under Python optimization. Finite observations do
not prove the primitive-content repair, the proposed Perron inequality or
positivity propagation. L2603 has its separate written universal proof.
