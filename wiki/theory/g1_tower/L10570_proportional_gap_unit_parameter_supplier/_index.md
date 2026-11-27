---
name: theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier
desc: Evaluation at one retains the original normalization and isolates a sufficient affine coefficient bound from homogeneous short-input counting.
tags: []
sources: []
id: L10570
statement: Let x0=2^13/a^10, a in {3,5}, and replace the grouped source polynomials of L10562 by P_delta(x0 y),C_delta(x0 y). Rephase an integral multiplier as U_delta=t^e_delta V_delta. Formal descent gives integral original inputs v_delta=a^(Emax-E_delta)V_delta(1), with log2 weighted input norm at most (37/120)log2(a)h^2+log2 H(V)+O(h+log(d+1)). At d=h on either progression of L10567, the coefficient system has more than twice as many unknowns as equations and integer row height 2^O(h), so nonzero evaluated homogeneous inputs with log2 H=O(h) exist. No odd-character conclusion follows from that count. If cofinally an odd-character tuple instead has d=O(h) and log2 H=o(h^2), then at a=3 the compatible bank is irrational and the fixed tape has no positive integer realizer. Fixed-degree full integer kernels transport between x and y by diagonal scaling followed by saturation only at 2 and a.
status: proved
tier: 0
depends_on:
- L10562
- L10563
- L10567
- L10568
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T11:25:45Z
---

# theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier/_proof|_proof]]: Evaluation at one retains the original normalization and isolates a sufficient affine coefficient bound from homogeneous short-input counting.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent verification,
strict-keystone ruling, fixed-tape exclusion or whole-pillar conclusion is asserted.

[[theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier/_proof|The proof]] gives the precise construction and limitations.

**Dependency roles.** [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 supplies the grouped source polynomials and their original normalization]]; [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct source deformation and its homogeneous coefficient estimate]]; [[theory/g1_tower/L10567_proportional_gap_odd_value_class/_index|L10567 supplies the exact odd-class value and original-bank consumer]]; [[theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift/_index|L10568 supplies cofinal polynomial membership with its complete cost]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-descent-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain,
exact arithmetic, retained witnesses and limitations. The uniform arguments
remain author-recorded proofs; finite replay does not promote their standing.

## Roadmap

The stated auxiliary result is complete. The useful cofinal coefficient bound
for the prescribed odd class remains open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/odd_descent|the affine polynomial sketch]].
