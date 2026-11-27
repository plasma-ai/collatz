---
name: theory/g1_tower/L10586_proportional_gap_minimum_class_lift
desc: "The complete finite flat lattice has a priced minimum-constant representative, with negative original-bank margin and no cofinal inference."
tags: []
sources: []
id: L10586
statement: "At h=6,a=3,d=15,g=36, the full integer direct-source flat lattice contains a vector with scalar constant k=10*3^18, total original coefficient one-norm H<2^192, and Euclidean norm less than 2^187. Its fully normalized primitive scalar pair has original-bank valuation 816 and pair one-norm bit-height 966, hence margin -150; its scalar tail does not satisfy constant-tail dominance. The homogeneous lattice has covering radius less than 2^193, and the real distance to its minimum nonzero layer lies strictly between 2^34 and 2^35. These statements concern only this finite domain and do not establish a useful cofinal height estimate."
status: proved
tier: 0
depends_on: ["L10563", "L10572", "L10583", "L10585"]
created: '2026-10-30T00:00:00Z'
updated: 2026-10-30T00:18:45Z
---

# theory/g1_tower/L10586_proportional_gap_minimum_class_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_proof|_proof]]: A complete homogeneous basis and exact minimum-class witness separate the real layer distance from the integral representative price.

***

**Standing.** Author-recorded finite result, tier 0. The minimum constant
class is priced, but its negative margin gives no tape exclusion. There
is no independent review or uniform height conclusion.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 defines the original source equations and bank]],
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies the entire normalization]],
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|L10583 supplies the complete primitive flat lattice and constant ideal]],
and [[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_index|L10585 supplies the covering bound]].

[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_proof|The proof and witness construction]]
retain the full coefficient cost and the failed tail-dominance test.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covering-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]]
names the exact input and the finite checks.

## Roadmap

The finite assertion is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|integral-selection sketch]]
still needs the joint nonzero-class and original-norm estimate for
unbounded source orders.
