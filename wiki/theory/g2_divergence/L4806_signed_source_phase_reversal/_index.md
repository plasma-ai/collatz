---
name: theory/g2_divergence/L4806_signed_source_phase_reversal
title: "Signed source corrections reverse across full shallow cuts"
desc: "Exact moment and Bernstein certificates on source 18 show C7<C4<0<C8 throughout the full regularization interval, while both forcing endpoints remain fixed."
tags: []
sources: []
id: L4806
statement: |
  For the positive shortcut 3x+1 source n=18 use the lift P_N of L4805
  and define C_N(lambda)=integral log(1+lambda*|P_N|^2)
  minus integral log(1+lambda*|F_N|^2), with normalized torus measures.
  The cuts 4,5,7,8 are full pd cuts of depth at most two, and
  C_7(lambda)<C_4(lambda)<0<C_8(lambda) for every 0<lambda<=1.
  Also C_5(lambda)-C_4(lambda)<0 for all sufficiently small positive lambda.
  Thus source-correction positivity and monotonic repayment across each shallow
  window are false even for one complete positive integer source.
status: proved
tier: 0
depends_on: [L4805]
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:55:48Z
---

# Signed source corrections reverse across full shallow cuts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4806_signed_source_phase_reversal/_proof|_proof]]: Exact moment and Bernstein certificates on source 18 show C7<C4<0<C8 throughout the full regularization interval, while both forcing endpoints remain fixed.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
