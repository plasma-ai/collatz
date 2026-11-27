---
name: theory/g1_tower/L11698_sharp_coset_cover
desc: |
  A proposed sharp bound on every guarded coset fails at the first order;
  an exact dual certificate applies to its full difference lattice.
tags: []
sources: []
id: L11698
statement: |
  For every integer r>=1, let Xi_r, m=3r, n=2r, E, z, q_j and W
  be the objects of L11697. Put i=m+1-n,
  b=max(0,E-mn-c_i-18(m+1)),
  Rbin=2^(mn)z^n 2^b/3^(mn).
  Then inf_(a in Xi_r) W(a)<=2(n+1)max(1,Rbin).
status: refuted
tier: 0
depends_on: [L11697]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:41:54Z
---

# theory/g1_tower/L11698_sharp_coset_cover

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11698_sharp_coset_cover/_refutation|_refutation]]: A full lattice index and a rational dual phase give an exact all-coset counterexample.

***

The [refutation](_refutation.md) is author-recorded, tier 0. At r=1 an
exact dual functional forces a tail norm above 2^37.743, whereas the
claimed upper bound is below 2^20.187. The difference lattice is proved
to be the full lattice, so a poor chosen basis cannot explain this failure.

**Dependency roles.** [[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697]] defines the nonempty guarded
coset and its exact prime congruences used in this counterexample.
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|checker]] independently tests the index,
dual integrality, phase and strict rational inequality.

## Roadmap

The all-order bound is refuted. The counterexample leaves the
[[theory/g1_tower/L11699_eventual_coset_price/_index|eventual bound with a subquadratic loss]] open; the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|finite cover account]] states its precise
consequence and its separate actual-H1 gap.
