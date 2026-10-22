---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence
title: Exact residual certificate checks
desc: |
  Reconstructed conductor witnesses, two-run residual repairs and a
  nonperiodic retained row pair, with exact contact, evaluation,
  literal errors and denominator cancellation. A nonbinary control
  tests the cost of removing a determinant root.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:19:52Z
---

# Exact residual certificate checks

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence/main.py|main.py]]: ...

***

The author checker `main.py` uses exact integers, rational polynomial
arithmetic and one python-flint thread. Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence/main.py
```

The default and `--quick` execute the same finite cases, normally in a
few seconds. `python -O` retains every guard. No cached output, search
or external source is read. Failures give a nonzero exit.

The inputs are explicit constructions: eight run-length pairs with
ell=h+1, four actual shifted plateau windows at n=6,7,8,10, and eleven
short-relation controls covering positive, negative and zero residual
exponents, unequal run ratios and noncoprime lengths. The general
unbalanced example uses n=12, J=ceil(sqrt(d)), and run lengths
h=273, ell=410.
Its failed J=4 certificate is retained beside the passing J=5
certificate; the asymptotic proof does not assert success at
every finite depth.

The changing-bias calculation reads the existing exact inputs at
`primitive_interval_approximation/evidence/assets/witnesses.json` and
`primitive_interval_approximation/arithmetic_selection/evidence/assets/spanning_witness.json`.
These paths are relative to the containing Perron route.
Only their two specified rows and common choice word are consumed.
No lattice discovery, full-span assertion or cached metric is needed:
the checker reconstructs contact, polynomial gcd, residual and actual
evaluations directly. Its runtime import closure is this program, the
repository `tools` package through `tools.Checker` and `evidence_parser`,
python-flint and the Python standard library. No other evidence
entry point is imported.

For each conductor example it checks the modular roots and exact gcd,
an integral monomial complement satisfying the necessary divisor,
and the repaired row. The actual-window cases price homogeneous
evaluations, the omitted literal tail, and the evaluated gcd on both
precision and size sides. It retains the failed n=7 finite inequality
and the failed high-degree residual at n=10. Equal remainder and tail
valuations are recorded without claiming their sum has that exact
valuation.

The literal control independently compares inverse-block iteration
with the coefficient polynomial for three odd continuations. This
checks the sign, powers and integer-form bounds; it does not identify
any of those finite completions with the infinite residual word.

Two nonbinary rational-point controls reconstruct a short formal pair
whose determinant has exactly one root at q. The checker verifies the
first forbidden coefficient, the compulsory evaluated conductor,
an explicit expensive complement, and exact local elimination without
degree growth. They test the need for a binary-specific hypothesis,
not an obstruction within the binary-ratio word class.

Two further controls use a Fibonacci sequence with separated
integer perturbations. Their coefficients remain positive with
adjacent ratios in [1,2], and the same conductor forces a large
correction price. The checker verifies the exact rational series,
contact, single determinant root, explicit correction and the
first ratio outside {1,2}. The all-index ratio bounds are proved
on the owning page; their finite checks are not that proof.

The universal conductor divisibility, its cofinal placement, the
uniform two-run height bounds, and the degree-slack theorem are
mathematical arguments on the owning pages. Finite passing samples
establish none of their quantifiers. In particular these checks
prove neither uniform evaluated nonvanishing nor L527.
