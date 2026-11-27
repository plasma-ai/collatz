---
name: theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_proof
title: "L11414: Proof"
desc: "A nonnegative conic lift proves nonvanishing at the unchanged original and retains primitive cancellation and the actual terminal mass."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11414: Proof

***

Write D(x)=qx-p. The h conic equations say
p a_i-q a_(i+1)=C e_i. Hence every R_i(C+Db) vanishes for i<h.
At the actual source, the recurrence gives S_0(Db)=d a_0, so

    g S_0(c)=C Z_0+d a_0>0.

This is an actual sign proof; it does not infer a sign merely from
c(p/q)!=0. The complete endpoint permits
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|the finite integer slab]]:
q^h divides S_0(c), and

    q^h<=S_0(c)<=(Z_0+1)C/g+delta(c_raw)beta^h/g.

For primitive cancellation normalize gcd(C,b_0,...,b_(K-1))=1.
A prime dividing g but not q forces b_(K-1),...,b_0,C all divisible
by that prime, by backward comparison of the coefficients of C+Db.
This is impossible. A prime dividing both g and C must therefore
divide q. As it is coprime to p, the constant coefficient C-pb_0
and forward comparison then force every b_j divisible by that prime,
again impossible. Thus gcd(C,g)=1. Evaluating the integer polynomial
q^K c_raw(p/q)=C q^K shows g|C q^K, hence g|q^K.
The case b=0 has C=1 after normalization and g=1.

Iterating the conic equations gives

    a_0=(C/p)sum_(i<h)beta^i e_i+beta^h a_h,
    xi_h=Z_0+(d/p)sum_(i<h)beta^i e_i.

Substitution into the source evaluation proves

    S_0(c)=(C/g)xi_h+(d/g)beta^h a_h.

Since the digits are binary, xi_h<=Z_0+1. This gives a second
upper bound with tail d a_h in place of delta(c_raw). Either
bound may be used, so their minimum is valid. In particular no
discarded endpoint is hidden in the price: a_h uses the digit
e_(h+K-1), the last admitted digit.

For the native rows q is a power of two; the primitive cancellation
is therefore precisely two-primary. No lower bound for its size is
proved. The positive real LP objective sum b/C does not minimize
C/g, the primitive coefficient norm, or the actual endpoint mass.

Positivity is indispensable. In the native negative fixed point
p=9,q=8,Z=-1,e=1, take C=1,b=1,g=8,c=x-1. Then
C Z_0+d a_0=0. Thus the sign proof does not exclude negative cycles.
For a bounded alphabet 0<=e<=E the correct envelope is Z_0+E
and the slab tail is E delta; using the binary price on the full
ceiling alphabet is invalid. Native five uses its own p=25,q=8
and d=17, with literal source transformation Z=17v+12.
