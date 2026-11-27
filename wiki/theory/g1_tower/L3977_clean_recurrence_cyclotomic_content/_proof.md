---
name: theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_proof
desc: Periodic transfer matrices at roots of unity, determinant multiplicity, and an elementary cubic degree bound.
tags: []
sources: []
created: 2026-10-28T21:03:33Z
updated: 2026-10-28T21:03:33Z
---

# theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_proof

Use the notation of the [claim](_index.md). The finite clean sequence
may be extended by the same forcing after its last required index;
this does not alter any matrix entry. No condition is placed on its
earlier head.

## Rank at a root of unity

Fix a primitive $d$-th root $\zeta$. At $Q=\zeta$, the vector

$$
w_n=(v_n,a_1^n,\ldots,a_s^n)^T
$$

has an upper triangular one-step transfer matrix with diagonal
$(\zeta^n,a_1,\ldots,a_s)$. The matrix is periodic in $n$ with
period $d$. Its $d$-step product, at every starting residue, has
diagonal

$$
\bigl(\sigma,a_1^d,\ldots,a_s^d\bigr),
\qquad \sigma=\zeta^{d(d-1)/2}=(-1)^{d-1}.
$$

Consequently the forward shift $T$ annihilates every component by

$$
(T^d-\sigma)\prod_{u=1}^s(T^d-a_u^d).
$$

For example, this follows by applying the characteristic polynomial
of the triangular $d$-step matrix separately in every residue class.
Repeated eigenvalues cause no difficulty. The recurrence has order
$(s+1)d$, so the Hankel matrix at $\zeta$ has rank at most that
number over the field containing $\zeta$ and $X$.

Expand each column of $A(Q)$ as its value at $\zeta$ plus
$(Q-\zeta)$ times a polynomial column. Any determinant term with
more than $(s+1)d$ columns from $A(\zeta)$ vanishes. It follows that

$$
(Q-\zeta)^{\max(0,N-(s+1)d)}\mid D_N(Q,X).
$$

This holds identically in $X$. Taking every primitive $d$-th root
and then every $d$ proves the claimed coefficientwise divisor. The
factors for different $d$ are coprime. After clearing constant
coefficient denominators, division by this monic integer polynomial
preserves integrality of the polynomial coefficients.

## Cubic degree and specialization

For $s=2$ let

$$
\delta_N=\sum_{d\ge1}\varphi(d)\max(0,N-3d),\qquad
M=\lfloor N/6\rfloor.
$$

The number of coprime ordered pairs in $\{1,\ldots,M\}^2$ is at
least $M^2/4$. Indeed noncoprime pairs are at most
$\sum_{k=2}^M\lfloor M/k\rfloor^2$, and
$\sum_{k\ge2}k^{-2}\le1/4+\int_2^\infty x^{-2}dx=3/4$.
The coprime count is $2\sum_{d\le M}\varphi(d)-1$. Hence

$$
\delta_N\ge (N-3M)M^2/8=N^3/576-O(N^2).
$$

Write the monic divisor as $\Psi_N(Q)$, of degree $\delta_N$.
Its homogeneous specialization

$$
\Omega_N=2^{10\delta_N}\Psi_N(3^8/2^{10})
$$

is an odd integer: the highest-degree term is odd, and every other
term is even. Every complex root of $\Psi_N$ has modulus one, so

$$
|\Omega_N|
 =\prod_{\zeta}|3^8-2^{10}\zeta|
 \ge (3^8-2^{10})^{\delta_N}=5537^{\delta_N}.
$$

Thus this factor lowers the real coefficient height without lowering
the two-adic precision. This alone says nothing about a nonzero source
value or the occurrence of finite-forcing windows on an integer orbit.
