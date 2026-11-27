---
name: theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss
title: "L11593: Source-zero poles and the Bezout degree loss"
desc: "L11593: Source-zero poles and the Bezout degree loss."
tags: []
sources: []
id: "L11593"
statement: "Under the positive integer path hypotheses of L11592, suppose J>=M>N, A,P are integer polynomials of degree at most N, A*E_J-P=0 modulo X^M, H_1=sum|a_i|, H_beta=sum|a_i|beta^i and C_J=y_0+(c/p)*E_J(beta). Then |p^N*(p*y_0*A(beta)+c*P(beta))|<=p^(N+1)*(y_0+K)*H_beta. If the source value p*y_0*A(beta)+c*P(beta) is zero, |A(beta)|<=(K*H_1/C_J)*beta^M. If A(0)!=0 and all its complex roots have modulus at least R>beta, then |A(beta)|>=|A(0)|*(1-beta/R)^deg(A). Moreover, for any two rational source-zero approximation pairs (A_i,P_i) at precision M and any polynomial Bezout identity C_1*A_1+C_2*A_2=1 over Q[X], the combined numerator P=C_1*P_1+C_2*P_2 has P(beta)=-p*y_0/c, agrees with E_J modulo X^M, and has degree at least M."
status: "proved"
tier: 0
depends_on: ["L11592"]
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:49Z
---

# L11593: Source-zero poles and the Bezout degree loss

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss/_proof|_proof]]: Complete author argument for source-zero poles and the bezout degree loss.

***

Under the positive integer path hypotheses of L11592, suppose J>=M>N, A,P are integer polynomials of degree at most N, A*E_J-P=0 modulo X^M, H_1=sum|a_i|, H_beta=sum|a_i|beta^i and C_J=y_0+(c/p)*E_J(beta). Then |p^N*(p*y_0*A(beta)+c*P(beta))|<=p^(N+1)*(y_0+K)*H_beta. If the source value p*y_0*A(beta)+c*P(beta) is zero, |A(beta)|<=(K*H_1/C_J)*beta^M. If A(0)!=0 and all its complex roots have modulus at least R>beta, then |A(beta)|>=|A(0)|*(1-beta/R)^deg(A). Moreover, for any two rational source-zero approximation pairs (A_i,P_i) at precision M and any polynomial Bezout identity C_1*A_1+C_2*A_2=1 over Q[X], the combined numerator P=C_1*P_1+C_2*P_2 has P(beta)=-p*y_0/c, agrees with E_J modulo X^M, and has degree at least M.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Dependency role: [[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_index|L11592 supplies the unchanged-source bank and conductor normalization]].

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
