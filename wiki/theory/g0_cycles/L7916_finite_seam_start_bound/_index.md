---
name: theory/g0_cycles/L7916_finite_seam_start_bound
desc: "An exact numerator maximum bounds every starting value in a fixed returned-sum seam cell."
tags: []
sources: []
id: L7916
statement: |
  For positive t-words of total E>=t, the maximum cyclic numerator
  is r(t,E)=3^(t-1)+2^(E-t+1)*(3^(t-1)-2^(t-1)).
  For a returned-sum pair of positive unit paths with totals a+H and
  a-H, H>0 and D=2^a-3^t>0, its sum S=x+2^H*y satisfies
  S<=[r(t,a+H)+2^H*r(t,a-H)]/D, so both starts are smaller than
  that bound. In the complete cell (t,a)=(17,27), all H=1,...,10
  give exactly 117 ordinary seams avoiding 1 and no sign reversal.
status: proved
tier: 0
depends_on: [L7905]
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:54:03Z
---

# theory/g0_cycles/L7916_finite_seam_start_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7916_finite_seam_start_bound/_proof|_proof]]: An exact numerator maximum bounds every starting value in a fixed returned-sum seam cell.

***

The start bound is derived from the cyclic path equations, not imposed
as an empirical cutoff. The finite conclusion leaves universal non-reversal open.

**Dependency roles.**
[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_index|L7905 supplies the returned-sum numerator and reversal identities]].

**Standing.** Author-recorded proof, tier 0;
no independent verification is claimed. See the [argument](_proof.md).

**How to verify.** Read the argument and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact executable evidence]].

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/complete_bounds|complete-bound formulation]] explains the
remaining ordinary unit target-existence obligation. This result does not
discharge it.
