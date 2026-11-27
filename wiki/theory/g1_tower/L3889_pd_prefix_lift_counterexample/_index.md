---
name: theory/g1_tower/L3889_pd_prefix_lift_counterexample
desc: A genuine depth-six present-dominated renewal of the positive source twenty-seven adds no bit to the least original-source residue.
tags: []
sources: []
id: L3889
statement: |
  For the shortcut map T(x)=(3x+1)/2 on odd x and x/2 on even x,
  let x_t=T^t(27), d_t=v2(x_t+1). The anchor t=33 has x_33=319,
  d_33=6 and 3d_33-2*33>=3d_u-2u for every u>=33, so it is
  present-dominated. In y=x+1 let a_t be the least residue in [0,2^t)
  realizing the first t parity letters of this one orbit. Then
  a_32=a_39=28, although the block from clock32 is E followed by
  six O letters leading from y_32=639 to y_39=3645. The block lift
  is zero because 639+1=2^7*5. Thus a local rule requiring a new
  original-source bit at every such pd renewal is false. No eventual
  rule under H1 or orbit-dependent depth threshold is refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:45:38Z
---

# theory/g1_tower/L3889_pd_prefix_lift_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3889_pd_prefix_lift_counterexample/_proof|_proof]]: A genuine depth-six present-dominated renewal of the positive source twenty-seven adds no bit to the least original-source residue.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. No
whole-target conclusion or strictly weaker keystone is asserted.

**Significance.** This decides a stated construction step in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source reciprocal proof sketch]],
while retaining its ordinary-source and cofinal gaps.

**How to verify.** Read the complete proof and its scope qualifications.
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/_index|exact finite controls]]
exercise the algebra and named witnesses; infinite statements rest on
the written argument, not on finite testing.

## Roadmap

The stated finite counterexample is proved by the exact trajectory and source lift. Simultaneous source congruences along an H1 tail remain open.
