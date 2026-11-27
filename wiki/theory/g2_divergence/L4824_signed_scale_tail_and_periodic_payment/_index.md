---
name: theory/g2_divergence/L4824_signed_scale_tail_and_periodic_payment
title: "Signed scale tails and a direct periodic payment"
desc: "An exact signed-tail criterion, its sharp monotone envelope, and a full-successor periodic trial preserve a permanent source allowance."
tags: []
sources: []
id: L4824
statement: |
  Use the scale-closed original retained bank of L4820, with full successor
  Q_N and costs w_r. For integer R>=0 and J>R define
  A_N(R,J)=sum_(r=R+1)^(J-1)(w_r-(3/4)w_(r-1)); for J<=R set A_N=0.
  Then A_N=(1/4)sum_(r=R+1)^(J-1)w_r+(3/4)(w_(J-1)-w_R) when J>R.
  For any decreasing upper profile g_r>=w_r>=0, put d=J-R-1.
  The sharp monotone upper bound is 0 for d<=0, d*g_(J-1)/4 for
  1<=d<=3, and (1/4)sum_(r=R+4)^(J-1)g_r+3*g_(J-1)/4 for d>=3.
  Set R=ceil(log_4 bit_length(n)), L=ceil(log_4 N),
  J=L+ceil(log_4(L+1))+2. If A_N(R,J)<=2^(-R), then
  M_N<=log(4)*(R+22/3+4*2^(-R))+1/(16(L+1)).
  For any bounded positive H2(V) history with minimal preperiod K and
  period p, w_r<=(2p+2)2^(-r)+(2K+2p)4^(-r) for every cut and scale.
  For n=2^m, m>=0, and n=(2^m-1)/3, even m>=2, and V>=1,
  A_N(R,J)<=2^(-R) at every sufficiently late cut of each fixed source.
  For these two families with R>=4 the stronger eventual inequality A_N<0
  holds. The bounded-history estimate also applies to positive signed-three
  and quinary H2 histories; no boundedness of an unknown history is assumed.
status: proved
tier: 0
depends_on: [L4820, L4819, L4816]
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:16:50Z
---

# Signed scale tails and a direct periodic payment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4824_signed_scale_tail_and_periodic_payment/_proof|_proof]]: Author proof of L4824: An exact signed-tail criterion, its sharp monotone envelope, and a full-successor periodic trial preserve a permanent source allowance.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.


[[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 supplies the original nested spaces, their monotone costs and the paid cutoff]]. [[theory/g2_divergence/L4819_two_endpoint_variational_payment/_index|L4819 pays both original endpoint monomials once per cut]]. [[theory/g2_divergence/L4816_retained_phase_bank_budget/_index|L4816 supplies the periodic column in the unchanged original bank]].

The sharper periodic bound evaluates Q_N directly. The signed identity keeps both its last scale row and the negative credit at R. The proof for the entire completion families uses a spatial isolation lower bound on w_R; it applies to the linear retained bank and is not silently transferred to a product enlargement.

The [proof](_proof.md) reduces the small family cases to four explicit rational upper profiles. The general actual-source cofinal signed estimate remains open in L4828. No converse for its particular numerical allowance is asserted.


The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/_index|shared exact evidence]] rebuilds the finite inputs and checks the stated identities. It does not infer an infinite supplier from finite successes.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed-tail and joint-product sketch]] states the remaining fixed-source arithmetic link toward L528.
