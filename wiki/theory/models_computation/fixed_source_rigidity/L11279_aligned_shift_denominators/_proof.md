---
name: theory/models_computation/fixed_source_rigidity/L11279_aligned_shift_denominators/_proof
title: "L11279: proof"
desc: "Author proof of coherent short-row sources have controlled denominators."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11279: proof

***

Let lambda=p/q. In each window define v_0=0 and
qv_(i+1)=pv_i+c_(m+i), and f_sigma(A)=sigma A(lambda)+sum_i a_i v_i.
Choose the L11278 row of degree at most D-1 in window m+1. Its translate
XA lies in window m, and both weights are <=B lambda^D<=R. Therefore

    f_(sigma_m)(XA)=f_(lambda sigma_m+c_m/q)(A)=0,
    f_(sigma_(m+1))(A)=0.

As A(lambda)!=0, the two sources agree. This also proves uniqueness in
each window. For a nonroot row of degree at most D put
X=q^D A(lambda) and Y=q^D sum_i a_i v_i. Both are integers, X!=0, and
sigma=-Y/X. Since |X|<=B p^D, the reduced denominator has that bound.

If v2(sigma_j)<0, the odd multiple p sigma_j has negative valuation and
the integral carry cannot cancel it. Thus

    v2(sigma_(j+t))=v2(sigma_j)-at,
    denominator(sigma_(j+t))>=2q^t.

At t=K-j this contradicts the denominator bound under the stated strict
inequality. This only proves integrality at those j with enough remaining
windows. It does not give a free integral continuation.

For the three native pairs q^4>p^3 and q^8>p^7 by exact integer comparison.
The first pays 2q^(4L)>B p^(3L) eventually. For an actual path, carry
annihilation gives q^L | sum_i a_i u_(m+i) by telescoping, and its absolute
value is at most eta lambda^m ||A||_lambda. For m<=4L the full price is
eta B lambda^(7L)<q^L, equivalent to eta B p^(7L)<q^(8L).
For a fixed eta this also holds eventually. It merely recovers the
already integral original, so it does not exclude the desired survivor.
