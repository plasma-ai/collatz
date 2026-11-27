---
name: theory/g1_tower/L10576_proportional_gap_flat_output_consumer
desc: "A nonzero integral scalar constant followed by a quadratic coefficient gap suffices at subquadratic input price; finite source tests leave that supplier open."
tags: []
sources: []
id: L10576
statement: "Suppose that for unbounded h the direct a=3 source deformation admits integer input tuples satisfying all five formal descent equations, of degree d=o(h^2) and total coefficient one-norm H with log2 H=o(h^2), whose unscaled scalar output is F0(u)=C+u^g T(u), C a nonzero integer and g>=epsilon h^2 for fixed epsilon>0. Then no positive integer realizes the entire shortcut word d_i=10+i, g_i=ceil(3(11+i)/10). This is a conditional consumer, not an assertion of its uniform supplier. The full h6,a3,d14 integer descent kernel has rank65; imposing gaps 1,18,36,54,72 gives ranks65,51,34,16,0 and the constant-image generators retained in the evidence. Two gap36 inputs satisfy exact real constant dominance but have primitive bank margins -387 and -396. At h12,a3,d120,gap144 the affine rational system has full row rank5189 in14520 columns; no useful integral height follows."
status: proved
tier: 0
depends_on:
- L3682
- L10562
- L10563
- L10572
- L10573
- L10574
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T17:48:19Z
---

# theory/g1_tower/L10576_proportional_gap_flat_output_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_proof|_proof]]: A nonzero integral scalar constant followed by a quadratic coefficient gap suffices at subquadratic input price; the uniform affine supplier remains open.

***

**Standing.** Author-recorded auxiliary result, tier 0. The statement's
conditional and finite clauses have their stated scopes. No fixed-tape
exclusion, whole-pillar result, strict-keystone classification, or
independent verification is asserted.

[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_proof|The proof]] states all parameters, dependency roles,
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
