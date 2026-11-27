---
name: theory/g1_tower/L3308_relaxed_phase_boundary_source
desc: |
  The entire contact-relaxed phase source is explicit; its exact
  boundary direction loses quadratically after the original prefix.
tags: []
sources: []
id: L3308
statement: |
  In L3299 let h,m>=2, D=hm, t=(h-1)m, U0=(1,1-2Z^m),
  U=Z^t U0, C=1+(1-Z)sum_(j=1)^h 2^j Z^(jm), E=1-2Z^(m+1),
  V=((C-Z^t)/(Z-1),(E-Z^t(1-2Z^m))/(Z-1)). For 0<=J<t the full
  integer source Gamma(D,2D-J) is exactly
  {Z^(t-J)P U0+qV : P integral, deg P<=J, q integral}.
  Its evaluated image at 2/3 or 2/5 has index 2^(2D-J+h+1).
  The exact boundary equation A(1)+B(1)=0 is equivalent to q=0,
  giving image rank one. For the h=4 original ramp of L3304 and m>=3,
  every nonzero image of this exact-boundary source has the same
  primitive direction as U. Its exact primitive value order is
  V_U=2m^2+7m-6 and every complete coefficient lift costs at least
  3^(2m^2-3m-2) after image-gcd division. The resulting paid margin
  is negative for every m>=10 and tends to minus infinity quadratically.
status: proved
tier: 0
depends_on: [L3299, L3304]
created: 2026-10-27T19:50:00Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3308_relaxed_phase_boundary_source

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3308_relaxed_phase_boundary_source/_proof|_proof]]: Polynomial-module coordinates identify every relaxed source row and expose the surviving direction's full prefix cost.

***

**Standing.** Author-recorded, tier 0; not independently reviewed.
The [proof](_proof.md) identifies the entire integer source, not only
selected rows. The image-index assertion uses the clearing degree D.

The theorem closes one specific
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/boundary_tests|exact-boundary repair]].
Its surviving direction has positive slope and intercept, so failure
comes from the complete prefix price, without removing a positive root.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/_index|Evidence]]
checks source equality, both multiplier evaluations and actual content.

## Roadmap

The restriction 0<=J<t and the exact boundary equation are essential.
The conclusion is not a height obstruction for the unrestricted source,
for larger contact releases, or for all H1 words. Full-fiber optimization
without the exact boundary equation remains live.
