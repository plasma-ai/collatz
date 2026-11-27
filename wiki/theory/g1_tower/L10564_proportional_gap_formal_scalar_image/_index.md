---
name: theory/g1_tower/L10564_proportional_gap_formal_scalar_image
desc: "The actual h6 scalar deformation has a 63-dimensional evaluated-null counterspace and an exactly determined rational polynomial scalar image."
tags: []
sources: []
id: L10564
statement: "For a=3,h=6, let M(u) be the five-row scalar-deformation matrix of L10563 and Phi its two formal scalar outputs. Over Q, ker M at degree<=13 is zero; at degree<=14 it has dimension 65, Phi is injective, and evaluation of Phi at u=1 has rank 2. Thus 63 dimensions have nonzero evaluated input and zero evaluated scalar output. The full Q[u]-image Phi(ker M) equals {(A,C): u^332 divides C-rho_<332 A}, where rho_<332 truncates the formal bank modulo u^332. M at degree<=20 is onto its coefficient target, so every actual rational descent input has a rational polynomial lift of degree<=21. No integral coefficient-height bound follows from these image statements. The degree13/14 rank assertions also hold for a=5."
status: proved
tier: 0
depends_on:
- L10563
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:33:44Z
---

# theory/g1_tower/L10564_proportional_gap_formal_scalar_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_proof|_proof]]: The actual h6 scalar deformation has a 63-dimensional evaluated-null counterspace and an exactly determined rational polynomial scalar image.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, strict-keystone ruling, fixed-tape exclusion or whole-pillar
conclusion is asserted.

[[theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_proof|The proof]] gives the exact construction,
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

The finite rational image and counterspace are settled at author standing. Quantitative integral representatives and two useful scalar directions cofinally remain open. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|The research sketch]]
keeps the remaining degree, height and independent-output obligations together.
