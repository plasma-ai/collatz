---
name: theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families
desc: |
  L9765: Two unbounded native merger families pay actual first boundaries with four extra incoming edges.
tags: []
sources: []
id: L9765
statement: |
  For every integer k>=0 let (x0,p0,y0)=(9051+20736k,7151+16384k,17185+39366k) and (x1,p1,y1)=(20391+20736k,16111+16384k,38713+39366k). The native words M0=(1,2,1,1,2) and M1=(1,1,2,1,2) take xi to yi; the respective native words (1,1,1,2,1,1,3,1,2) and (1,1,1,2,1,1,1,3,2) take pi to yi. In both families 81pi=64xi-33 and 0<pi<xi. The meeting lies strictly inside xi's first moving-height block. If that block has T odd edges, then m_(T+4)(B(xi))<xi. At x=20391 specifically, B(x)=36749, T=10, m_10(36749)=20391 and m_14(36749)<=16111. For any fixed initial reserve q>=0, m_(q+T_j)(B^j(x))/x is nonincreasing along the actual boundaries of x.
status: proved
tier: 0
depends_on: [L9757]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_proof|_proof]]: Complete native progression proof, fixed original-depth reserve and an exact first-boundary separation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the unbounded native families. The exact value m_10 at the named
boundary is a complete finite inverse exclusion in the shared evidence.

**Dependency role.** [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 transports a finite inverse budget along a shared actual tail]].

**Evidence.** Run the [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]] with `--native-selection-only`. It replays the
two families, exact boundaries, full m_10 exclusion and native controls.

**Changed consumer.** The incoming budget is T+4, with four paid once
at the original source. This is separate from the T-budget assertion
and D16. Uniform eventual strict improvement, even with this reserve,
is open.

## Roadmap

The stated result has no remaining mathematical obligation; uniform eventual strict improvement with this reserve is open, as stated above.
