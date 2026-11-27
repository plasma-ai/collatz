---
name: theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport
title: "Nonlinear reset and exact halving-packet transport"
desc: "Actual parity resets retain a signed covariance and a nonnegative nonlinear penalty; halving terminals have exact odd-successor identities under the original denominator weights."
tags: []
sources: []
id: L4841
statement: |
  For complex Laurent polynomials A,B on the two torus and lambda>0, let Z=|A|^2+|B|^2, R=2Re(A conjugate(B)), Y=Z+R,
  and W_lambda(X)=integral lambda X/(1+lambda X) over normalized two-torus Haar measure.
  Then W_lambda(Y)-W_lambda(Z)=Gamma-K, where
  Gamma=integral lambda R/(1+lambda Z)^2 and
  K=integral lambda^2 R^2/[(1+lambda Z)^2(1+lambda Y)]>=0.
  The identity also holds after a common spatial root average of Z and R.
  Let T_(a,c)(x)=x/2 for even x and (ax+c)/2 for odd x,
  with a>=3 odd and c in {-1,1}. For a finite original history,
  remove its finite initial even head and split successor monomials s^(t+1)u^(x_(t+1))
  into odd-step terms B and halving terms A_1,A_0 by odd and positive even
  position within each halving packet. Exactly A_1=s^(-1)A_0(s,u^2)+C,
  where C consists of the unpaired odd-position packet terminals.
  Remove the possible time-N term from C to obtain C_int. Its actual next
  odd successors B_C obey B_C(s,u^2)=s u^c C_int(s,u^a).
  For the subset C_pair whose odd successor and following halving are inside
  the cut, the two-step outputs K_pair obey K_pair(s,u^4)=s^2 u^c C_pair(s,u^a).
  For any bounded measurable weight w, define
  P_m w(s,u)=(1/m)sum_(v^m=u)w(s,v) and R_(a,b)w=P_a[w(s,u^b)]. Then integral w|B_C|^2 equals
  integral(R_(a,2)w)|C_int|^2, and integral w|K_pair|^2 equals
  integral(R_(a,4)w)|C_pair|^2. No independent phase substitution is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:49:07Z
---

# Nonlinear reset and exact halving-packet transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_proof|_proof]]: Author proof of L4841: Actual parity resets retain a signed covariance and a nonnegative nonlinear penalty; halving terminals have exact odd-successor identities under the original denominator weights.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or formal verification.

The stated reset is a scalar resolvent identity, so it does not require any external analytic theorem. Its packet specialization preserves the original time phase and every successor.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/_index|The packet construction states the remaining permanent mass payment]]. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/evidence/_index|Exact integer and rational evidence replays the finite controls]].

## Roadmap

This result supplies identities or necessary constraints and does not prove L528 or its logarithmic supplier.
