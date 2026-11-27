---
name: theory/g0_cycles/shifted_gcd/L2744_consumer_exclusion
title: "L2744: Exclusion of the exact all-phase consumer class"
desc: "L2744: Exclusion of the exact all-phase consumer class."
tags: []
sources: []
id: "L2744"
statement: "Let delta>=2, M=2^delta-1, and let q be an integer with 1<q<=strip23(M) and gcd(q,6M)=1, where strip23 removes all factors two and three. There is no primitive closed sequence of positive ordinary integers V_i, each coprime to q, with nonnegative integers k_i and 2^(1+delta*k_i)V_(i+1)=3V_i+q*(2^(delta*k_i)-1)/M. The common gcd of the V_i is not required to be one."
status: "open"
depends_on: ["L2731", "L2743"]
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2744: Exclusion of the exact all-phase consumer class

[[theory/g0_cycles/shifted_gcd/_index|..]]

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the exact-H normalization]]. The comparison modulus delta may be a proper divisor of H. [[theory/g0_cycles/shifted_gcd/L2743_coprime_denominator/_index|The equality d=q at exact H has an extra coprimality hypothesis]] and cannot be inserted into this consumer without justification. The equivalence below fixes the domain; it is not a proof of the exclusion.

## Exact word formulation

Write H=gcd(e_i-1), M_H=2^H-1 and use D,tau_H,d,U_i from L2731.
For a chosen delta dividing H, put M_delta=2^delta-1, J=M_H/M_delta,
and form T_i(delta) using t_i(delta)=(2^(e_i-1)-1)/M_delta. Then

    T_i(delta)=J T_i(H),
    tau_delta=tau_H*gcd(d,J),
    d_delta=d/gcd(d,J),
    V_i=(J/gcd(d,J))U_i.

These follow by multiplication of the defining numerator sum and taking
gcd with D. At every phase gcd(V_i,d_delta)=1. Set
h=gcd(d_delta,M_delta). The original reduced denominator and numerators are

    q=d_delta/h,       n_i=2M_delta V_i/h-q.

The all-phase condition M_delta divides n_i+q is equivalent to h dividing
V_i, because h is odd. Coprimality makes this equivalent to h=1.
Consequently the precise word-domain conditions are

    d_delta=q,  1<q<=strip23(M_delta),  gcd(q,6M_delta)=1,
    e_i=1 modulo delta.

The V_i need not have common gcd one. Conversely these conditions
reconstruct every ordinary numerator and the closing row. Since q<M_delta
and V_i>=1, all reconstructed values exceed one. A proof of the global
shifted-gcd bound excludes this class because G>=2M_delta>2q.

The word 1^19,13 has exact H=12, M_H=4095, d=808182895 and
gcd(d,M_H)=65. Yet modulo M_3=7 its all-phase condition holds and its
reduced denominator 12433583 is coprime to seven. The size clause fails,
so this is not a consumer counterexample. It shows that dropping the
proper-divisor formulation requires an additional theorem. The consumer
has no parameter q at delta=2 or delta=4; its least parameter pair is
delta=3,q=5. The further shared-value bridge to a whole cycle exclusion
remains open.

**Standing.** Open; no proof or counterexample is supplied.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated exclusion remains open.
