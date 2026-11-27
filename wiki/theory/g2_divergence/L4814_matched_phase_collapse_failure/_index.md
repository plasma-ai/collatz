---
name: theory/g2_divergence/L4814_matched_phase_collapse_failure
title: "One matched correlation direction fails on the ordinary cycle"
desc: "Collapsing all eligible spatial phases to their autocorrelation-weighted direction leaves a fixed fraction of diagonal energy unpaid on the cycle 1,2."
tags: []
sources: []
id: L4814
statement: |
  For the shortcut source x_0=1, x_(2t)=1, x_(2t+1)=2, take V=2
  and S_(N,r), a_N and Lambda_(N,4^(-r)) as in L4807. Put
  V_N=sum_(alpha in S_(N,r),alpha!=0) a_N(alpha) chi_alpha and let
  beta_(N,r) be the minimum of Lambda over span{1,V_N}. For every
  fixed integer r>=0, beta_(N,r) tends to 1 as even N tends to infinity.
  Thus this collapsed trial satisfies neither a bound C*2^(-r) for
  every r on unbounded full-pd cuts nor a bounded sum over r<J_N
  when J_N tends to infinity. These failures occur on one bounded
  ordinary source, not merely on changing seeds or a formal tape.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# One matched correlation direction fails on the ordinary cycle

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4814_matched_phase_collapse_failure/_proof|_proof]]: Author proof of L4814: Collapsing all eligible spatial phases to their autocorrelation-weighted direction leaves a fixed fraction of diagonal energy unpaid on the cycle 1,2.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

The [proof](_proof.md) gives the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|shared exact evidence]] reconstructs the finite witnesses and controls; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source supplier remains open in L4817.
