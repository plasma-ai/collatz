---
name: theory/g2_divergence/L4808_periodic_coherent_filter_bound
title: "The coherent filter bound holds on every bounded history"
desc: "A finite period filter belongs to the prescribed shallow-lag support and bounds its cost by (K+2p+1)2^-r, retaining every terminal factor."
tags: []
sources: []
id: L4808
statement: |
  Let x_t be a bounded positive integer orbit of T_a,c, a>=3 odd,
  c=1 or -1, with preperiod K, period p, and H2(V). Define the coherent
  supports S_N,r and minimum costs b_N,r exactly as in L4807, using this
  same history and V. Then b_N,r<=(K+2*p+1)*2^(-r) for every N>=1 and r>=0.
  This allows positive signed and quinary cycles and makes no boundedness
  assertion about an unknown source.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:55:48Z
---

# The coherent filter bound holds on every bounded history

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4808_periodic_coherent_filter_bound/_proof|_proof]]: A finite period filter belongs to the prescribed shallow-lag support and bounds its cost by (K+2p+1)2^-r, retaining every terminal factor.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
