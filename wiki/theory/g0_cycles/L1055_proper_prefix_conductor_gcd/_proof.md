---
name: theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_proof
desc: "Argument and exact scope for L1055."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_proof

***

Set $u=2^A3^{-K}$, $v=2^a3^{-k}$,
$\Gamma=\langle2,3\rangle\times\langle2,3\rangle$, and
$f(X,Y)=X-1$, $g(X,Y)=Y-1$.
The field is $\mathbb Q$, coordinate dimension is 2, group rank is 4,
degrees are 1, and logarithmic coefficient heights are zero.
The polynomials are fixed, nonconstant, coprime and both equal $-1$
at the origin. Thus all polynomial hypotheses of
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin 2019, Theorem 1.1]] hold.

The coordinate heights satisfy

$$
h(u)=A\log2,\qquad h(v)=\max(a\log2,k\log3)\le A\log2.
$$

Let $G=\gcd(2^A-3^K,2^a-3^k)$. It is prime to 6, and $\log G$
is exactly the outside-$\{\infty,2,3\}$ part of the generalized
logarithmic gcd of $u-1,v-1$. All other terms in Definition 1.4 are
nonnegative. Off the finite exceptional union $Z$, the theorem therefore
gives $\log G<\eta A\log2$.

Each translate of a proper algebraic subgroup of $\mathbb G_m^2$
is contained in an equation

$$
u^r v^s=\lambda,\qquad (r,s)\ne(0,0).
$$

For a disconnected subgroup, a nonzero character annihilates its identity
component; raising it to a power kills its finite image. This yields the
same displayed equation. If a translate meets $\Gamma$, its $\lambda$
is a rational S-unit; otherwise it is irrelevant.

If $\lambda=1$, independence of the primes 2 and 3 implies
$rA+sa=0$ and $rK+sk=0$. The determinant hypothesis $Ak-aK\ne0$
forces $r=s=0$, a contradiction. Thus this case contains no points under study.

If $\lambda\ne1$, reduce modulo $G$. Since $u=v=1$ modulo $G$
and their denominators are units, $\lambda=1$ modulo $G$.
Hence $G$ divides the nonzero numerator of $\lambda-1$, a fixed integer
for this translate. Take $C_\eta\ge1$ to be the maximum of the absolute
values of these finitely many numerators and 1. The bound
$G\le C_\eta2^{\eta A}$ follows on and off $Z$.
The theorem is used only for the existence of $Z$; no method for computing
that set or the resulting constant is supplied.

When $\gcd(A,K)=1$, equality $Ak=aK$ would force $K\mid k$,
which is impossible for a proper prefix. Thus the bound is uniform over
every proper prefix. A fixed product of $s$ such pivots obeys

$$
\gcd\left(\Delta,\prod_{j=1}^s(2^{a_j}-3^{k_j})\right)
\le C_{\eta/s}^{,s}2^{\eta A},
$$

by bounding the gcd of a product by the product of the gcds.

The determinant assumption cannot be removed. For
$A=4t,K=2t,a=2t,k=t$, the pivot is $4^t-3^t$ and divides
$4^{2t}-3^{2t}$, exponentially large in $A$.
Here $u=v^2$, so the identity translate is met.
The finite evidence checks these exceptions and the elementary prefix
relations $2^{|Ak-aK|}=3^{|Ak-aK|}=1\pmod G$.

This arithmetic also has sign and multiplier analogues if the maximum
coordinate height is retained. It is not asserted to distinguish the
positive 3x+1 cycle problem from maps with known cycles.
