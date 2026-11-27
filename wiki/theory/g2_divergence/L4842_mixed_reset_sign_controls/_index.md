---
name: theory/g2_divergence/L4842_mixed_reset_sign_controls
title: "Exact local sign controls for mixed resets and packets"
desc: "One actual shallow source has positive integrated covariance absorbed by its penalty; another violates a packet count sign, and a forcing-failing tape defeats the strict count-and-halving repair."
tags: []
sources: []
id: L4842
statement: |
  Use the reset quantities of L4841 for the positive shortcut 3x+1 map.
  At source 26,N8,lambda=1/16, Gamma lies strictly between 13/10000
  and 133/100000, while K>=3/1960, hence Gamma-K<-1/5000.
  The terminal x8=1 is full pd of depth one.
  For a head-free ternary packet split put Z=|A_1+A_0|^2+|B|^2,
  U=|A_1|^2+|A_0+B|^2 and Psi=W_lambda(U)-W_lambda(Z).
  Source81,N16 has o=#B=6,p=#A_1=6,q=#A_0=4,
  terminal 1 full pd of depth one, integral Z^2=388 and integral U^2=384.
  At lambda=4^-9 it satisfies Psi>3lambda^2>0.
  There is also an explicit 384-term distinct positive output tape with
  all 128 even steps equal to actual halvings, o=256,p=q=64,
  A_1=s^(-1)A_0(s,u^2) and no unpaired terminals. It has
  integral Z^2=473064, integral U^2=455976, and Psi>0 at lambda=4^-11.
  This tape fails its odd successor equations and is not an integer orbit.
  Thus neither the weak count o>=p on actual sources nor strict count
  10o>17(p+q) plus exact halving packets alone implies Psi<=0.
status: proved
tier: 0
depends_on: [L4841]
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:49:07Z
---

# Exact local sign controls for mixed resets and packets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4842_mixed_reset_sign_controls/_proof|_proof]]: Author proof of L4842: One actual shallow source has positive integrated covariance absorbed by its penalty; another violates a packet count sign, and a forcing-failing tape defeats the strict count-and-halving repair.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or formal verification.

[[theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_index|L4841 defines the exact reset and packet quantities used here]]. The evidence retains full time and spatial phases and decides every displayed sign with rational bounds.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/_index|The packet construction states the remaining permanent mass payment]]. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/evidence/_index|Exact integer and rational evidence replays the finite controls]].

## Roadmap

This result supplies identities or necessary constraints and does not prove L528 or its logarithmic supplier.
