---
name: theory/g0_cycles/shifted_gcd/L2739_union_certificate/_refutation
title: "Union of raw and normalized size certificates"
desc: "Author-recorded argument for L2739."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Union of raw and normalized size certificates

***

The retained exponent list `union_failure_word.json` in the shared
evidence assets defines a word with

    K=15601, E=24727, H=2, M=3,
    D=2^24727-3^15601, tau=1, q=D, G=6.

Reconstruct T_0 by its exact sum in L2731, and every T_i by
2^e_i T_(i+1)=3T_i+D t_i, including the closing row. All T_i are
distinct and M min T_i>D, proving primitivity and minimum greater than
one. Coprimality gcd(D,T_0)=gcd(D,2M)=1 gives the reduced denominator D.
The replay checks that every stripped point, every nonzero raw
difference and every difference of stripped points exceeds D/M.

Here is the complete finite reduction used for the pair check. Put
Q=floor(D/M), and fix positive t2,t3. A pair x!=y with
strip(x-y)<=Q must satisfy at least one of

    x=y modulo 2^t2,
    x=y modulo 3^t3,
    |x-y|<=Q*2^(t2-1)*3^(t3-1).

Otherwise both removed valuations are below their thresholds and the
remaining stripped value exceeds Q. The checker groups all values by
each residue and examines every pair in each group, then sorts the
values and examines every pair in the specified ordinary-difference
window. With t2=36,t3=18 this examines 282874 raw and 328273 normalized
exceptional pairs, with possible repeated checks. Every checked stripped
difference exceeds Q; all omitted pairs do so by the displayed reduction.
This covers all 121687800 unordered raw phase pairs without a quadratic
replay. The checker is also compared with exhaustive pairs on small sets.

The candidate union is therefore false. The actual ratio G/(2q)=3/D
is much less than one. The witness closes exactly and refutes the
certificate supplier, not the target. It does not prove that every
finite local family or every higher-arity certificate must fail.
Complete four-core tests among the least 40,80 and 160 distinct stripped
cores also fail on this word; their finite scope is recorded separately.
