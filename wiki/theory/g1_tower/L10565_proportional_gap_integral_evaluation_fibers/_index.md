---
name: theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers
desc: "Integral evaluation fibers give a full fixed-input lattice and an intrinsic degree-four coefficient lower bound at h12."
tags: []
sources: []
id: L10565
statement: "For an integer d>=1 and a rational polynomial matrix M, K_d=ker M intersect Z[x]^n of degree<=d, reduced b/c with c>0, and E_d(U)=c^d U(b/c), ker(E_d restricted to K_d)=(cx-b)K_(d-1). A primitive v in the rational span of E_d(K_d) has minimum positive multiple given by the denominator lcm of its coordinates in an integer image basis, and the integral fiber admits the exact Gram--Schmidt covering bound stated in the proof. For the a=3,h=12 rational-parameter matrix of L10562 at d=4, each of the two fixed normalized original input lines identified in the proof has the following property: every nonzero integer polynomial tuple on that input line has coefficient maximum H>=2^993. Each line has a nonzero evaluated lift with H<2^998. This bound does not cover other inputs with the same scalar output, higher degrees or other orders."
status: proved
tier: 0
depends_on:
- L10562
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:33:44Z
---

# theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_proof|_proof]]: Integral evaluation fibers give a full fixed-input lattice and an intrinsic degree-four coefficient lower bound at h12.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, strict-keystone ruling, fixed-tape exclusion or whole-pillar
conclusion is asserted.

[[theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_proof|The proof]] gives the exact construction,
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

The general fiber identities and the two finite lower bounds are complete at author standing. The scalar-preserving repair changes the input and therefore lies outside this obstruction. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|The research sketch]]
keeps the remaining degree, height and independent-output obligations together.
