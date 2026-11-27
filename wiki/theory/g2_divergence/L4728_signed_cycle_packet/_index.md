---
name: theory/g2_divergence/L4728_signed_cycle_packet
title: A signed-cycle packet gives a priced common-tail rewrite
desc: An exact positive-source family has price gain 2^h; source height prevents this packet alone from improving cofinal anchors of a fixed divergent source.
tags: []
sources: []
id: L4728
statement: >-
  For every integer h>=1 and positive odd integer u satisfying
  9^(h-1)*u=1 modulo 128, let n=2^(3h+1)*u-5 and
  m=2^(2h+1)*u-1=(n+5)/2^h-1. Then 0<m<n. The actual odd-exponent
  prefixes (1,2)^h,3,4,a from n and 1^(2h),2,3,a+2 from m reach
  one common positive odd state, for the actual terminal exponent a,
  and their full multiplier prices have ratio P_m/P_n=2^h.
  Hence, if n diverges, Lambda(m)=Lambda(n)/2^h, and the two sources
  have H2 simultaneously. For the same packet begun at z on a fixed
  divergent source, improvement over that original source requires
  2^h>P_t, its price to z. But 2^h<=((z+5)/2)^(1/3), so this
  condition fails at every sufficiently late such anchor. The new
  source has v2(m+5)=2 and therefore cannot immediately begin another
  packet of this form.
status: proved
tier: 0
depends_on: [L4706]
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:22:38Z
---

# A signed-cycle packet gives a priced common-tail rewrite

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4728_signed_cycle_packet/_proof|_proof]]: Actual exponent words merge with gain 2^h, whose source-height bound defeats a cofinal original-source supplier.

***

**Standing.** Complete author-recorded proof, tier 0. No independent
review or solution of L528 is asserted.

Odd exponents refer to the actual accelerated 3x+1 histories. A
word's price is 3^r/2^L for r odd steps and total halving exponent L.
Lambda is the limiting source value x_j/P_j on a divergent history.
The [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|finite positive potential and divergent multiplier from L4706]]
supply the late-anchor conclusion. All other arithmetic is explicit
in [_proof.md](_proof.md).

## Roadmap

The rewrite and its height limitation are complete. This excludes
the specified family as a potential-minimal divergent-H2 source,
not as a possible nonminimal divergent source. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/packets|source-paid reset analysis]] retains finite extensions,
their failures and the missing original-source coverage theorem.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/_index|portable evidence]] replays exact sources
and alternative predecessors without inferring an infinite source
from a family of finite realizations.
