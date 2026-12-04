---
name: theory/models_computation/unit_return_trace/L8148_commuting_radix_height
title: "Commuting radix chains and the ordinary-height boundary"
desc: "Commuting radix chains and the ordinary-height boundary."
id: "L8148"
statement: "Let r>=1 be an integer, m>=3 odd, q_i>=2 even and coprime to m, D=product(q_i)-m^r nonzero, and (Ly)_i=q_i*y_(i+1)-m*y_i. On B=product_i{1-q_i,...,m-1}, let d^(2)_i=kappa_i mod 2 and d^(m)_(i+1)=q_i^(-1)*kappa_i mod m, and R_a(kappa)=(kappa-L*d^(a))/a. Both maps preserve B and commute, so their linearizations define the stated length-two Koszul complex. For u,v>=0, u+v>0, the raw mixed trace equals 1+gcd(2^u*m^v-1,abs(D)). For c in {-1,1} with x=L^(-1)(c*1)>0, the rank-one anchor J_c(e_0)=e_(c*1) has tr(S_2^u*S_m^v*J_c)=1 exactly when x is integral and 2^u*m^v>max(x). A nonintegral x of maximum at most H has a negative tail coordinate whenever 2^u*m^v>H*max(m,max(q_i))."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Commuting radix chains and the ordinary-height boundary

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8148_commuting_radix_height/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let r>=1 be an integer, m>=3 odd, q_i>=2 even and coprime to m, D=product(q_i)-m^r nonzero, and (Ly)_i=q_i*y_(i+1)-m*y_i. On B=product_i{1-q_i,...,m-1}, let d^(2)_i=kappa_i mod 2 and d^(m)_(i+1)=q_i^(-1)*kappa_i mod m, and R_a(kappa)=(kappa-L*d^(a))/a. Both maps preserve B and commute, so their linearizations define the stated length-two Koszul complex. For u,v>=0, u+v>0, the raw mixed trace equals 1+gcd(2^u*m^v-1,abs(D)). For c in {-1,1} with x=L^(-1)(c*1)>0, the rank-one anchor J_c(e_0)=e_(c*1) has tr(S_2^u*S_m^v*J_c)=1 exactly when x is integral and 2^u*m^v>max(x). A nonintegral x of maximum at most H has a negative tail coordinate whenever 2^u*m^v>H*max(m,max(q_i)).

The radix maps are chain maps, but the rank-one anchor is only a
degree-zero operator. Its extendibility is a separate, false assertion
for this particular complex. The height boundary is an exact finite
integrality test and does not give a cycle exclusion.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
