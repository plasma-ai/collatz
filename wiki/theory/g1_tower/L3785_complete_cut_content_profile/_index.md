---
name: theory/g1_tower/L3785_complete_cut_content_profile
desc: |
  All outside-content profiles of cuts in one finite complete reset word
  are explicit gcd profiles; every profile is attained by positive integer realizers.
tags: []
sources: []
id: L3785
statement: |
  Fix a finite complete selected-anchor word of the positive integer
  shortcut map T, with k>=1 resets, a positive odd bank realizer M_*,
  and bridge equations 2^K_(j,l) m_l=3^D_(j,l) m_j+E_(j,l).
  Put out(z)=z/(2^v2(z)3^v3(z)) for positive integers, F_j=out(E_(j,k)),
  I=lcm_(j<k) F_j and, for each positive integer realizer, B=out(m_k)
  and g_j=gcd(out(m_j),B). Then g_j=gcd(B,F_j), and the set of joint
  profiles (g_j)_(j<k), as the positive integer realizer varies, is
  exactly {(gcd(r,F_j))_(j<k): r in Z/I Z}. Every such profile occurs
  infinitely often among M(t)=M_*+2^(K_(0,k)+1)t, t>=0. In particular
  all capacities g_j=F_j can be attained simultaneously. For j<l<k,
  gcd(g_j,g_l) divides out(E_(j,l)); for every set J of cuts,
  product_(j in J) g_j divides
  B product_(j<l in J) gcd(out(m_j),out(m_l)). The pair factors cannot
  generally be deleted even if every adjacent pair of banks is coprime.
  These are finite-word assertions, not an infinite fixed-source realization.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# theory/g1_tower/L3785_complete_cut_content_profile

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3785_complete_cut_content_profile/_proof|_proof]]: Primewise bridge inventories, simultaneous finite-word saturation, and an actual integer overlap counterexample.

***

The [proof](_proof.md) characterizes the simultaneous cut demands and
retains their bridge overlap. Increasing the number of cuts supplies an
upper inventory constraint, not a lower bound for useful common content
along one original source.

**Standing.** Author-recorded elementary proof and explicit finite
counterexample, tier 0. No independent review is claimed. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
exact evidence command]] regenerates the counterexample, saturation
realizers and complete parity words. It also tests the profile identities
and repeated bridge factors; no infinite integer orbit is inferred.

## Roadmap

The finite profile classification is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cut_inventory|cross-endpoint
repair]] preserves congruences on the same original source but still needs
a nonzero arithmetic estimate. L527 remains open.
