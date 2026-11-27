---
name: theory/g1_tower/L3923_fixed_source_cone_exclusion
desc: No smaller positive source reaches any bank in the complete deep-block cone at source 871.
tags: []
sources: []
id: L3923
statement: |
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Define
  C={871} union {2^j*871+c : j>=1, c a positive odd integer,
  c<(227/115)*2^j-1}. For every integer u with 1<=u<871
  and every integer L>=0, T^L(u) is not in C.
  No bound on L, incoming odd count, price or excursion is imposed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:37:42Z
---

# theory/g1_tower/L3923_fixed_source_cone_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3923_fixed_source_cone_exclusion/_proof|_proof]]: Complete trajectory and boundary-forest reductions certify the infinite cone exclusion.

***

**Standing.** Author-recorded, tier 0. The complete finite reduction
and its two author checks have not been independently reviewed.

The [proof](_proof.md) uses complete smaller-source trajectories;
the bound on height is a verified consequence, not an imposed cutoff.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/_index|stopped-source argument]] explains why this
refutes universal cone admission while leaving H1-conditioned admission
open. Source 871 later leaves the deep-block grammar and descends.

## How to verify

Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|shared exact checker]] from the repository
root. It checks every smaller odd source to the known cycle and,
separately, every boundary excursion from below 871. The proof
reduces all clocks and the infinitely many cone banks to these checks.

## Roadmap

The stated exclusion is closed at author standing. A pointwise
supplier for a fixed hypothetical H1 source remains open.
