---
name: theory/g1_tower/L10583_proportional_gap_full_flat_price
desc: "A complete primitive flat lattice certifies finite bounds for every nonzero constant class and an original-source witness."
tags: []
sources: []
id: L10583
statement: "For h=6,a=3,d=15,g=36, the full integer direct-source flat lattice has rank 103 and constant-image ideal (10*3^18). Every nonzero vector has Euclidean norm greater than 2^169; a nonzero-constant vector has total coefficient one-norm less than 2^182, and the last successive minimum is less than 2^184. The retained witness has exact constant-tail dominance and primitive original-bank valuation 813 and pair bit-height 974, hence margin -161. In the same degree 15 source domain, a nonzero constant is rationally feasible at gap 132 and impossible at every gap>=133. These are finite statements, not a cofinal height theorem."
status: proved
tier: 0
depends_on: ["L10563", "L10572"]
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T23:27:46Z
---

# theory/g1_tower/L10583_proportional_gap_full_flat_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_proof|_proof]]: A complete primitive flat lattice certifies finite bounds for every nonzero constant class and an original-source witness.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent review, fixed-tape exclusion, or strict-keystone classification is asserted.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the formal source equations and the original bank]], and [[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies the complete coefficient normalization]].

[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_proof|The proof]] gives the precise argument, controls and limits.

## How to verify

Read the proof and its named premises. Run the complete finite suite from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --flat-lattice-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes the exact inputs and arithmetic. Finite checks do not certify an asymptotic supplier.

## Roadmap

The stated auxiliary result is complete at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] retains the cofinal nonzero-constant height requirement.
