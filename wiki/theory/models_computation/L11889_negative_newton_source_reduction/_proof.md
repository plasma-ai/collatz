---
name: theory/models_computation/L11889_negative_newton_source_reduction/_proof
desc: "An eternal positive native source must have negative Newton coefficients at infinitely many orders."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11889_negative_newton_source_reduction/_proof

***

Suppose an eternal positive source existed, and put a_k=Delta^k f_0 at its
unchanged origin. The native bounds give constants c,C>0 with

    c r^n <= f_n <= C r^n,  1<r=9/8<2.

The a_k are ordinary integers. They cannot be eventually nonnegative.
Otherwise, for some K, write Newton's exact finite expansion as

    f_n=P(n)+sum_(j=K)^n binom(n,j) a_j,

where P is the fixed polynomial made from j<K. Whenever k>=K and a_k>=1,
evaluation at n=2k gives

    4^k/(2k+1) <= binom(2k,k) <= C r^(2k)+|P(2k)|.

This is false for all sufficiently large k. Hence a_k=0 eventually, making
f a polynomial, again contradicting its positive exponential lower bound.
Thus an eternal positive source must have negative a_k for infinitely many
k. This elementary argument needs neither a natural-boundary theorem nor an
external Diophantine premise.

Define the finite negative cone K_k to consist of positive ordinary sources
whose first k+1 binary native digits exist and satisfy Delta^k f_0<0.
By (NEG), every member is <=L_k-M_k. Then the following supplier is exactly
E9-equivalent:

    NC: Every source in every K_k has finite binary native lifetime.

NC implies E9 by the sign consumer, and E9 trivially implies NC. L529 implies
NC through the held L529=>E9 implication. No reverse implication to L529,
strict weakness or K status is supplied. This is a new explicit source family
on which the necessary E9 case can be attacked, not an exclusion of it.

The strongest finite candidate tested here is

    Q2: g in K_k ==> its native lifetime is at most 2k.

[[theory/models_computation/L11891_finite_negative_newton_lifetimes/_index|L11891 establishes the finite range k<=20]]. A proof of Q2 is not given, and
Q2 is not known to follow from L529 or E9. It is a trial sufficient estimate;
the adopted target remains NC, allowing any proved finite lifetime bound.
The exact missing induction must retain both terms g_0+D_k(e) in (NEG),
native guards and the same source as the word extends. No inequality
propagating that budget through arbitrary order has been proved here.

Two cheap inductions are explicitly false. Negativity need not persist until
native exit: at order five, source 9664 has digits 0010010 and consecutive
fifth differences (-1,0). Nor is reaching a positive difference a permanent
discharge: at order six, source 4374016 has digits 0001010111 and sixth
differences (-1,6,-1,6). Its states and final failed guard are retained in
the exact output. A sign-only state is therefore insufficient for NC. A
source-and-weighted-mismatch transport is the surviving candidate.
