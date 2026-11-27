---
name: theory/g1_tower/L10770_bounded_spread_clock_coprimality/_proof
desc: |
  Author proof of L10770, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10770_bounded_spread_clock_coprimality/_proof

***

Let $M$ be the minimum. Normalize each odd integer bank to
$x=m/2^\ell\in[M,2M)$, where $\ell=\lfloor\log_2(m/M)\rfloor$.
The normalized points are distinct: equality for two odd banks would
force their levels, and then their banks, to be equal. All levels lie
between zero and $L$.

The images before dyadic normalization are
$y=Qx+\sigma2^{-\ell}$. If $x'<x''$, multiply their difference by
$2^{\max(\ell',\ell'')}$. It is a positive integer. The corresponding
adverse toll difference has absolute value at most $2^L-1$. Hence the
images are strictly increasing when $2^L\le Q$, for either toll.

For positive toll the first point is $M$, with image $QM+1$, and
$y_{\rm last}<2QM+1<2(QM+1)$. For negative toll, the stronger
$2^{L+1}\le Q$ gives the cyclic boundary inequality as well:

$$Q(2M-x_{\rm last})>2-2^{-\ell_{\rm last}}.$$

Indeed, multiplying the left side by $2^{\ell_{\rm last}}$ gives
at least $Q$, while the multiplied right side is
$2^{\ell_{\rm last}+1}-1\le2^{L+1}-1<Q$. Thus in either asserted
domain the ordered images lie in one interval of multiplicative width
less than two. Folding them into $[M,2M)$ preserves cyclic order.

The map on the normalized bank set is therefore a cyclic-order-preserving
permutation, hence a rotation. If $p$ points wrap past the endpoint and
the common lower normalization exponent is $k$, the normalization
exponents are $k$ on $t-p$ points and $k+1$ on $p$ points. Primitivity
gives $\gcd(p,t)=1$ (with $p=0$ allowed only when $t=1$).
The original exponents are
$K_i=k_i+\ell_i-\ell_{i+1}$, so the level differences telescope and
$N=kt+p$. This proves $\gcd(N,t)=1$.

For odd $Q$, failure of $2^{\lfloor\log_2R\rfloor}\le Q$ means
$R\ge2^{\lceil\log_2Q\rceil}$. This gives the last assertion.

Integer spacing is essential. At $Q=9$, the primitive rational word

$$(5,2,3,3,3,4,3,3,3,3,3,4,3,3,3,3,4,3,3,3,3,3)$$

has $N=70$, $t=22$, reduced denominator $195820718533800070543$,
minimum $1093921921110684601805/195820718533800070543>1$, and ratio
less than four. All its rational edges have exact valuations and natural
unit banks, but $\gcd(N,t)=2$. Its fractional spacing does not satisfy
the positive-integer difference used in the proof.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
