---
name: theory/g1_tower/L10585_proportional_gap_homogeneous_covering
desc: "Full homogeneous rational spans give covering bounds without a saturation-index penalty; two exact source profiles retain all polynomial directions."
tags: []
sources: []
id: L10585
statement: "Let L be a Euclidean lattice of rank at least two, phi:L->Z nonzero, phi(L)=kZ with k>0, and x the least-norm real preimage of 1. If s=rank(L)-1 independent vectors in L0=L intersect ker(phi) span L0 over R and have norm at most B, then mu(L0)<=sB/2 and the minimum constant class k has a representative of norm at most sqrt(k^2||x||^2+(sB/2)^2), without a saturation-index hypothesis on their span. For the direct proportional-gap sources at a=3, the homogeneous polynomial module with scalar output divisible by u^g has minimal indices 14 repeated 33 times, 15 repeated 36 times and 19 repeated 6 times at h=6,g=36; at h=12,g=144 they are 39 repeated 16 times and 40 repeated 99 times. These finite profiles supply no uniform integral height theorem."
status: proved
tier: 0
depends_on: ["L10563", "L10583", "L10584"]
created: '2026-10-30T00:00:00Z'
updated: 2026-10-30T00:18:45Z
---

# theory/g1_tower/L10585_proportional_gap_homogeneous_covering

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_proof|_proof]]: Homogeneous shifts preserve scalar jets; full rational spanning gives a covering upper bound with the complete constant-layer cost.

***

**Standing.** Author-recorded auxiliary result, tier 0. The covering
bound is uniform integral geometry; the two source profiles are finite.
No tape exclusion, independent review or strict-keystone ruling follows.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 defines the source equations]],
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|L10583 supplies the complete finite flat lattice]],
and [[theory/g1_tower/L10584_directional_constant_price/_index|L10584 supplies the affine layer identity]].

[[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_proof|The proof]]
explains the rational-spanning condition and why the constant generator
cannot be omitted.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covering-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]]
states the exact finite coverage and inputs.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|integral-selection sketch]]
still needs uniform original-coefficient heights and a paid nonzero layer.
