---
name: theory/g1_tower/L10574_proportional_gap_real_first_pair
desc: "An explicit real first-pair remainder and a bounded-digit counterfamily isolate the source-specific value-selection gap."
tags: []
sources: []
id: L10574
statement: "For the direct scalar deformation of L10563, h>=6, a in {3,5}, integer inputs of degree d and total coefficient one-norm H satisfy the explicit real first-Taylor remainder bound (RT) in the proof, with decay coefficient tau_a=(8597/900)(log2(a)-13/10). If a=3, d and log2 H are O(h), and the nonzero scalar output has degree at most sigma h^2 for sigma<tau_3/log2(3), its first pair has real relative error tending to zero and the complete original-bank price of L10572. A quadratic rational rank gain in the stated degree-cut system suffices to select such cheap inputs. Neither uniform supplier is proved. The generic radial-value inference is false: there exist integer B_N with v2(B_n)>=13n/10, nonzero constant, radial norm at 2^(-13/10) at most (N+1)3^10/2, and B_N(1/3)=3^(-10N)."
status: proved
tier: 0
depends_on:
- L3682
- L10562
- L10563
- L10572
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T17:48:19Z
---

# theory/g1_tower/L10574_proportional_gap_real_first_pair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_proof|_proof]]: An explicit real remainder estimate pays the first Taylor pair; a bounded-digit counterfamily prevents a generic radial value inference.

***

**Standing.** Author-recorded auxiliary result, tier 0. The statement's
conditional and finite clauses have their stated scopes. No fixed-tape
exclusion, whole-pillar result, strict-keystone classification, or
independent verification is asserted.

[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_proof|The proof]] states all parameters, dependency roles,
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
