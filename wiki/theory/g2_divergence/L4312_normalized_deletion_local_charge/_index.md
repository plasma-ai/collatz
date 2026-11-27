---
name: theory/g2_divergence/L4312_normalized_deletion_local_charge
title: A fixed residual deletion ratio with vanishing local reciprocal cost
desc: |
  An explicit convergent family keeps normalized deletion ratio 249 at globally shallow-pd cuts while the reciprocal cost of its whole fixed prefix tends to zero.
tags: []
sources: []
id: L4312
statement: |
  In shifted shortcut 3x+1 notation let L=70, O=41 and
  K_h=82*3^51*h for h>=1. The ordinary positive integer sources
  z_0(h)=28+2^70*(2^K_h-1)/3^41 follow the length-70 word of
  source 28, reach 2^K_h+1, then reach the 2,3 cycle.
  The cuts B=(11,14,36,42,59) are globally pd with depths
  (2,3,3,3,3). At common terminal scale 59 their value-difference
  gcd and genuine multiplier are g=4,d=6561; after deleting 11
  they are g_del=16,d_del=14703201. Thus q=8964,
  I=d_del/d=2241 and I/3^(O_14-O_11)=249 for every h.
  Nevertheless sum_(0<=j<70) 1/z_j(h)<70*3^41*2^(1-K_h),
  which tends to zero. Hence no finite constant C depending only
  on the depth bound, fixed word and cut pattern, but not the source,
  can bound log(249) by C times that local reciprocal sum on all
  such histories. No fixed-divergent-source estimate is refuted.
status: proved
tier: 0
depends_on: [L4308]
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:21:53Z
---

# A fixed residual deletion ratio with vanishing local reciprocal cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4312_normalized_deletion_local_charge/_proof|_proof]]: A fixed finite word, preserved minor gcds and an explicit convergent continuation prove the uniform local-charge counterfamily.

***

**Standing.** Author-recorded counterfamily, tier 0. The [proof](_proof.md)
establishes its infinite continuation and exact content invariants
symbolically; no enormous lifted source needs to be materialized.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|Executable evidence]]
reconstructs the base word, prefix minors and modular lift checks.

## Roadmap

This refutes the specified uniform local charge, including after
removing the automatic prefix multiplier from the deletion index.
It does not refute L528, a source-dependent initial allowance, or a
nonlocal estimate using one fixed divergent source. Such an estimate
would need its own additional quantity and proof.
