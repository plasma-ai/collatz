---
name: theory/models_computation/L11169_short_source_identity_filters/_proof
title: "Short source-identity filters — proof"
desc: "A complete image-box count pays the two extra jet rows before applying ordinary integrality."
tags: []
sources: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Short source-identity filters — proof

Put n=T+1, m=L-1 and W=ceil(w_0 lambda^(T+L)). The specialized
integer constraint matrix has m rows s_(i+j)-s_i and m rows
w_(i+j)s_(i+j)-w_i s_i. Their entries have absolute values at most1
and2W, respectively. Thus the image of the box {0,...,H}^n under
these rows has at most

```text
(2nH+1)^m(4nHW+1)^m <= (15n^2 W)^m H^(2m)
```

values for H>=1. This estimate needs no independence among the rows.

Clear the first jet row by q^(2T); its entries are
p^(2i)q^(2T-2i), bounded by M_2=p^(2T). Clear the second row by
q^T; its entries are
p^i q^(T-i)((p+q)w_i-p s_i), whose absolute values are bounded by
an integer M_1 with log M_1=O_(p,q,w_0)(T). For example, use the
ceiling of p^T((p+q)w_0 lambda^T+p). Both M_1,M_2 are at least1.
Their extra image factor is at most9n^2 M_1 M_2 H^2. Therefore
the full number of images is at most K_T H^(2m+2), where

```text
K_T=(15n^2 W)^m 9n^2 M_1 M_2.
```

For all large T, n>2m+2. Choose an integer H just greater than
K_T^(1/(n-2m-2)). Then H^n>K_T H^(2m+2); two box points have the
same image and their difference is a nonzero integer kernel vector
with infinity norm at most H. Because the original w_0 is fixed,

```text
log K_T=(5/16)T^2 log lambda+O_(p,q,w_0)(T log T),
n-2m-2=T/2+O(1),
log H <= (5/8)T log lambda+O_(p,q,w_0)(log T).
```

This proves the stated bound for each epsilon>0.

Both source coefficients vanish by the two jet equations, so
P_gamma(X) is the constant N_0. By
[[theory/models_computation/L11168_binary_quadratic_source_jets/_index|L11168's
ordinary-source divisor and two-jet bound]],

```text
q^(2L) | N_0,
|N_0| <= (p+q)nH.
```

If q^9>p^5, then
delta=(1/2)log q-(5/8)log lambda>0. Choose epsilon<delta. The size
is strictly below q^(2L) for all large T. Since N_0 is an integer,
it must be zero, hence P_gamma is identically zero. Choosing a smaller
epsilon than a given requested one proves the simultaneous statement.

For p=3,q=2, put e_i=2ceil(3y_i/2)-3y_i in {0,1} and s_i=1-e_i.
Then w_i=y_i+1 is one positive ordinary integer sequence of the required
kind for all i. The strict margin is 2^9>3^5. No family of moving sources
or merely 2-adic survival enters this example.

At one jet rather than two, the same source already has a nonconstant
positive-root example. At T=12,L=3 the vector

```text
(27,24,-25,4,45,-74,15,-14,8,0,0,0,0)
```

satisfies the two moment conditions and the quadratic jet equation,
and P_gamma(X)=-(45/8)X+45/4. Its value at w_0=2 is zero. The
shared evidence recomputes the sequence, memberships and polynomial
coefficients exactly; this finite example is not used in the asymptotic
box proof.

**Verification.** Author proof, tier 0. The theorem gives no nonzero value
and no claim about the minimum norm of an off-kernel vector.
