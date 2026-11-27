---
name: theory/g1_tower/L3458_dilated_odd_index_persistence/_proof
desc: Modular cancellation forces odd seven throughout the unreleased range, while a bounded-coefficient two-block pair has positive evaluations.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3458_dilated_odd_index_persistence/_proof

Write $N(Y)=1+2Y+4Y^2$, $D(Y)=1-8Y^4$, and
$F_k=N(X^k)/D(X^k)$. Modulo seven, the numerator and denominator
have exactly the common factor $Y-1$. For example
$N=(Y-1)(4Y+6)$ modulo seven, and the other numerator root is
two, which is not a root of $1-Y^4$. Their reduced polynomials are
coprime. Substituting $X^k$ preserves a Bezout identity, so the common
factor has degree exactly $k$, even when seven divides $k$.
The reduced numerator has degree $k$ and denominator degree $3k$.

Take $D_0=4k,L=8k-c$, $0\le c<k$. Reducing any integral
contact pair modulo seven and multiplying by the reduced denominator
gives a polynomial of degree at most $7k<L$ with order at least
$L$. It is identically zero. Hence every reduced pair is a polynomial
multiple of the coprime reduced rational pair. At $x=2/3$ modulo
seven, that pair cannot have both entries zero. The evaluated image over
$\mathbb F_7$ has rank at most one.

Over $\mathbb Q$, the displayed rational function is reduced with
denominator degree $4k$. Indeed a zero of $N(Y)$ satisfies
$(2Y)^3=1$, and then $D(Y)=1-Y$; $Y=1$ is not a zero of
$N$ over $\mathbb Q$. Substitution again preserves coprimality.
The exact rational-pair subspace in degree $4k$ has dimension one,
whereas the contact space has dimension at least
$2(4k)+2-L=c+2\ge2$.

The [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|fixed-order rank criterion]] therefore gives evaluation rank two. To see the relevant
part directly, over $\mathbb Q$ the kernel at any nonzero rational
evaluation point is its linear factor times the lower-degree contact space.
The rank is thus independent of the evaluation point. If it were one,
every cross product of two pairs would vanish at every nonzero rational
point, hence identically. All pairs would represent the same rational
function, contradicting the displayed dimension count.

The full image is therefore a rank-two lattice whose reduction modulo
seven has rank at most one. Its index is divisible by seven. Choosing
$k>c$ refutes each proposed universal fixed-release odd-unit rule.

## A positive pair after two complete blocks

Each block has reset depths $(k,k,2k)$ and all gaps one. Two complete
blocks, starting at depth three, determine the source below degree $8k$:

$$
 1+2X^k+4X^{2k}+8X^{4k}+16X^{5k}+32X^{6k}+O(X^{8k}).
$$

Later toll coefficients have valuation at least six. The integral pair

$$
 P=1+2X^k+4X^{2k},\qquad Q=1-8X^{4k}
$$

has contact at least $8k$. Every coefficient of $Q\Phi-P$
starting there has valuation at least six, for every later reset
continuation. Its dyadic value at $2/3$, and its cleared error, have
valuation at least $8k+6$. This uses actual gap-one tolls through the
two complete blocks, not only their support positions.

The cleared values are

$$
 A=3^{4k}+2^{k+1}3^{3k}+2^{2k+2}3^{2k},\qquad
 B=3^{4k}-2^{4k+3}.
$$

For $k\ge2$, $0<A<3\cdot3^{4k}$ and
$0<B<3^{4k}$. For the first inequality divide by $3^{4k}$,
use $(2/3)^k\le4/9$, and bound
$1+2(4/9)+4(4/9)^2<3$. For the second, at $k=2$ already
$8(2/3)^8<1$, and this expression decreases with $k$.
Thus at the stated initial source the full paid norm satisfies

$$
 \frac{2^{8k+6}}{A+27B}
    >\frac{64}{30}\left(\frac{256}{81}\right)^k.
$$

The coefficients are bounded in absolute value by eight, and the positive
evaluations supply a guard. Content removal can improve the bound but is
not needed for it. If the family is used after an earlier original prefix,
the weights must instead include that full prefix; the displayed norm
applies to the specified initial source only.

The evidence tests $k=2,3,5,8$, including changes to the next toll
and their positive integer realizers. Its observation that releasing
$c=k$ removes the odd factor in those tests is not an all-order
optimal-release claim. As $k$ varies, these are different finite
prefixes. No theorem selects them cofinally on one actual H1 orbit.
