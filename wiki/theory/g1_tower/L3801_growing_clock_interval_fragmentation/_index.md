---
name: theory/g1_tower/L3801_growing_clock_interval_fragmentation
desc: Finite growing-clock floor survivors have exponentially many interval components even with a uniform envelope.
tags: []
sources: []
id: L3801
statement: |
  Fix h>=2 and any strictly increasing integer clocks
  D_i=K_i>=max(h,8). For each finite length n>=1 allow all unit tolls
  0<C_i<2^floor(951 K_i/1000), where unit means prime to six.
  Put N_n=sum_(i<n)K_i. In one source period of length
  3*2^(N_n+1), restricted to M=1 modulo six, the full set of positive
  integer sources whose first n steps satisfy
  2^K_i m_(i+1)=3^D_i m_i+C_i with all banks prime to six
  has at least 2^(951 N_n/1000-3n) distinct elements and at least
  2^(951 N_n/1000-3n-K_0) maximal intervals in that progression.
  Every such source has m_j<2M(3/2)^N_j for 1<=j<=n.
  Thus bounded interval complexity fails even with increasing clocks
  and one source-independent envelope constant. Sources vary across
  words and lengths; no infinite fixed-source path is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:07:20Z
---

# theory/g1_tower/L3801_growing_clock_interval_fragmentation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3801_growing_clock_interval_fragmentation/_proof|_proof]]: Finite growing-clock floor survivors have exponentially many interval components even with a uniform envelope.

***

The [proof](_proof.md) gives the exact finite algebra and the stated
scope. This is an author-recorded result, tier 0; no independent review,
formal verification, or solution of L527 is claimed.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|endpoint-direction approach]] explains its role in
the open cofinal upper-charge construction. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|portable finite evidence]] checks the displayed
identities and controls; its finite domains do not prove an infinite-path
exclusion.

## Roadmap

The stated result is closed at author standing. The cofinal supplier and the arbitrary-length fixed-bank cycle obligation remain open; neither follows by passing to a growing dimension in a fixed-dimensional constant.
