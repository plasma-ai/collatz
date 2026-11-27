---
name: theory/g1_tower/L10575_proportional_gap_two_theta_constraints
desc: "Separate theta descent gives necessary simultaneous Pade conditions and exact finite low-degree exclusions, without a cofinal normality conclusion."
tags: []
sources: []
id: L10575
statement: "For h>=6, a in {3,5}, m=floor(18h/5), D=floor(h/6), z=D+1, every degree-d direct descent input of L10563 has separate projected theta numerators G_s with F0 Phi_s-G_s=0 mod u^kappa and deg G_s<=J+d, where kappa=binom(m+h+1,2)-h(h+1)-z^2 and J=binom(m+z,2)+(h-z)(h-z+1). For each h in {18,24,30,60,120}, a in {3,5}, d=10h, no such input has nonzero F0 of degree at most floor(17h^2/10): the necessary coefficient system has full column rank modulo 1000000007 and hence over Q. This finite statement implies no cofinal impossibility or source feasibility from positive modular nullity."
status: proved
tier: 0
depends_on:
- L10563
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T17:48:19Z
---

# theory/g1_tower/L10575_proportional_gap_two_theta_constraints

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_proof|_proof]]: Separate scalar descent of both theta terms imposes a simultaneous Pade system and yields finite low-degree exclusions.

***

**Standing.** Author-recorded auxiliary result, tier 0. The statement's
conditional and finite clauses have their stated scopes. No fixed-tape
exclusion, whole-pillar result, strict-keystone classification, or
independent verification is asserted.

[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_proof|The proof]] states all parameters, dependency roles,
normalizers, controls and remaining obligations.

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --real-selection-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] specifies the retained inputs, exact arithmetic,
finite domains, selectable parts and limitations. No finite calculation
establishes the uniform input-price estimate.

## Roadmap

The auxiliary statement is complete at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_selection|The real-selection sketch]] records the source-specific affine gap and the
failed generic shortcuts. The target remains open.
