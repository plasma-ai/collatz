---
name: theory/g1_tower/L10563_proportional_gap_scalar_deformation
desc: "Scalar deformation preserves exact source precision and gives cheap nonzero evaluated inputs, without a scalar escape conclusion."
tags: []
sources: []
id: L10563
statement: "For a in {3,5}, eta in {-1,1}, h>=6, m=floor(18h/5), D=floor(h/6), and delta=-D,...,D+1, deform the normalized L3693 sources by r -> ur, including the factor u^S_delta, S_delta=2hm+h^2+h-delta^2. With k0=m+h+1 and kappa_delta=binom(k0,2)-2hk0+S_delta, their normalized field remainder has exact u-order kappa_delta and exact v20 at u=1 equal to 26 kappa_delta+275k0+20(h+delta)-200. The five coefficientwise scalar-descent equations admit, for every h, a degree-at-most-10h integer tuple U with log2 coefficient height O(h), U(1) nonzero, and full original weighted source price at most (37/120)log2(a)h^2+O(h). Nonzero evaluated scalar output or an independent scalar pair is not asserted."
status: proved
tier: 0
depends_on:
- L3693
- L10562
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:33:44Z
---

# theory/g1_tower/L10563_proportional_gap_scalar_deformation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_proof|_proof]]: Scalar deformation preserves exact source precision and gives cheap nonzero evaluated inputs, without a scalar escape conclusion.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, strict-keystone ruling, fixed-tape exclusion or whole-pillar
conclusion is asserted.

[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_proof|The proof]] gives the exact construction,
quantifiers and limitations.

## How to verify

Read the proof and its named dependencies. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-fibers-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes
all inputs, exact arithmetic, runtime and finite coverage. A successful
replay confers no independent review and no unbounded-order conclusion.

## Roadmap

The short-input assertion is complete. The open two-output estimate and its original-bank consumer are kept in the scalar-fiber research sketch. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|The research sketch]]
keeps the remaining degree, height and independent-output obligations together.
