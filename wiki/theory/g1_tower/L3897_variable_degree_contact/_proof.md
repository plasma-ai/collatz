---
name: theory/g1_tower/L3897_variable_degree_contact/_proof
desc: Normality fixes the full contact rank; polynomial division identifies the integral kernel and odd-local density pays the real quotient minimum.
tags: []
sources: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# theory/g1_tower/L3897_variable_degree_contact/_proof

***

Use the notation of the claim. Define K_(H,N) for every 0<=H<N by
the same contact equations. All statements below concern the full
coefficient source, including f_0.

## Rank and the entire kernel

The n equations with rows k=n,...,2n-1 and columns l=0,...,n-1
have determinant, up to column reversal, h_n. Consequently
K_(n-1,N)=0. The balanced contact matrix has its n-1 independent
rows among these rows and has n+1 columns, so K_(n,N) has rank two.
For H>=n its N-H-1 rows remain independent: they are a subset of
the same independent rows on the first n columns. The kernel rank is
H+1-(N-H-1)=2(H-n+1).

If a contact pair (P,C) has zero evaluation at q_0=2/a, both
polynomials are divisible over Q[q] by aq-2. This polynomial is
primitive in Z[q], since a is odd. Gauss's lemma makes both quotients
integral when P,C are integral. Write them as R,S. Their degrees are
at most H-1, and

$$
(aq-2)(Rf-S)=Pf-C=O(q^N).
$$

The factor has nonzero constant coefficient, hence Rf-S=O(q^N).
Thus R belongs to K_(H-1,N), with S=[Rf]_(<=H-1). Conversely any
such R gives a zero-image degree-H contact pair after multiplication
by aq-2. This proves the asserted entire integral kernel. At H=n
it is zero, so the balanced image has rank two. Its degree embedding
in every larger H retains rank two.

Take any rational balanced basis (P_1,C_1),(P_2,C_2).
Its determinant vanishes to order N and has degree at most N. It is
nonzero because evaluation is injective, so it is kappa q^N with
kappa nonzero. For any degree-H contact pair the adjugate formula
expresses its two multiplier polynomials as cross determinants
divided by kappa q^N. Each numerator vanishes to order N and has
degree at most H+n. The quotient degrees are at most H-n. This also
proves linear independence of the 2(H-n+1) shifted balanced pairs.

## Complete metric and the odd lift

Let the rows of B be an integral coefficient basis, let I be its
two-column image matrix, and let G be its positive definite weighted
Gram matrix. A real coefficient row x has image xI and norm squared
xGx^t. Minimizing under xI=z gives

$$
x_*=zQ I^tG^{-1},\qquad
Q=(I^tG^{-1}I)^{-1},\qquad
\|x_*B\|_H^2=zQz^t.
$$

No entry or cross term of G is discarded. The formula is invariant
under every rational change of coefficient basis.

For z in the complete odd-saturated image there is an odd-local
lift P_0 with image z: divide an integral lift of d z by its odd d.
The difference P_*-P_0 lies in the real zero-image kernel. An integer
basis spans that real kernel, and rational coefficients with odd
denominators are dense in R. Approximate the difference in that
basis with odd-denominator coefficients. This gives odd-local contact
lifts P approaching P_* while retaining the image z exactly.
Clearing their common positive odd denominator D gives an integral
lift with image D z and cost ||DP||_H/D=||P||_H. The full odd image
gcd is at least D, so dividing by that content costs no more.
Multiplication and division by odd scalars preserve whether Yu+v=0.
The argument applies even when P_* itself has an even denominator.
It asserts an infimum of allowed lifts, not attainment by that lift.

For H+1<N, the pair (P/a,C/a) has the same image in degree H+1
as (P,C) in degree H, and its weighted norm is identical. Division
by a is allowed over the odd-local coefficient lattice. This proves
both the inclusion of complete odd images and the inequality of
real quadratic forms.

## Full-source precision

For an actual positive integer orbit let e_j,J_j,f_j,Y be as in
the statement. The original-bank identity is Y=-f(2/a) in Z_2;
it follows by iterating the chart identity through all even runs
and odd steps, whose remainder has valuation tending to infinity.
Equivalently, if Y_j is the chart bank at the odd endpoint before
odd step j, then

$$
Y+\sum_{i=0}^j f_i(2/a)^i
=\frac{2^{j+J_j}}{a^j}Y_j.
$$

The endpoint is odd, so Y_j=(a-2)x_j+eta is even; this also proves
the convergence just used. Complete contact gives

$$
Yu+v=-a^H\sum_{k\ge N}[Pf]_k(2/a)^k.
$$

In each term, the source index k-l is at least N-H. Its coefficient
is divisible by 2^J_(N-H-1), including when eta=-1. Evaluation adds
at least N further powers of two. Odd-local coefficient denominators
and complete odd image division do not change the precision. This
proves N+J_(N-H-1), with the original prefix intact.

The algebra transports to a=5,eta=1 and a=3,eta=-1. It supplies no
upper size estimate and uses no positivity except in the statement's
actual-orbit setting. The multiplier-three contradiction requires a
separate positive-integer source bound and a cofinal nonroot supplier.
