---
name: theory/g1_tower/L3295_adjacent_pade_image/_proof
desc: |
  Kink minors give rank, Gauss's lemma identifies the integral vertical
  kernel, and reduction in a parallelogram bounds an escaping row.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:30:00Z
---

# theory/g1_tower/L3295_adjacent_pade_image/_proof

[[theory/g1_tower/L3295_adjacent_pade_image/_index|..]]

***

## Cancellation rank and evaluated rank

Write a_j=q^(-phi(j)). The r cancellation rows of the Q-system are
(a_(n+1+j-i))_(0<=i<=n), 0<=j<r. A consecutive r-column minor
starting at i=t is (a_(K+j-i))_(0<=i,j<r), with K=n+1-t.
The possible K comprise [r,n+1]. This interval contains a multiple
of h. The strict-kink determinant in
[[theory/g1_tower/L3294_phase_kink_pade/_index|L3294]] is nonzero
there, so the rational source space has dimension n+1-r. Its
integer points span it because all equations are rational.

Since A_j is nonzero, both coefficients of E_j vanish exactly when
Q(w_j)=P(w_j)=0. The adjacent points are distinct and nonzero.
Consequently the four-coordinate image is zero exactly when P and Q
are both divisible by S=(w-w_k)(w-w_(k+1)). Dividing by S reduces
their degree bounds by two and preserves order n+r+1 at zero.
The smaller problem has r+2 cancellation rows. A consecutive minor
can be centered at any K in [r+2,n-1]. This interval contains at
least h consecutive integers because n-r>=h+2. Its rows are full
rank by the same kink argument. Its nullity is n-r-3, so the image
has rank (n+1-r)-(n-r-3)=4. Nonzero scalar normalizations do not
change rational rank.

## Integral projection kernel

The primitive integer polynomial

    f_k(w)=3^(k+1)w-2^(k+2)

has root w_k. If E_k(Q)=0, then both Q and P vanish there. Gauss's
lemma gives Q=f_k Q1 with Q1 in Z[w]; division also gives P=f_k P1
with P1 in Q[w]. The degrees are at most n-1. Since f_k(0) is
nonzero, Q1 H-P1 has the original order n+r+1. In particular
P1=[Q1 H]_(<=n-1) and Q1 belongs to Gamma(n-1,r+1). Conversely
every such smaller pair multiplied by f_k belongs to Gamma(n,r)
and is killed by E_k. This proves equality of integral modules,
rather than just equality of rational spans.

Evaluation at the second point gives

    f_k(w_(k+1))=-2^(k+2)/3.

Multiplication of both source polynomials by f_k multiplies the raw
second pair by this scalar. Including the two joint normalizations
and the second alignment factor gives exactly gamma from the card.
The first projection is alpha_0 J(n,r,k) by definition. This proves
the stated exact sequence; in particular the scaled smaller module
is integral even if gamma is rational. A basis of the vertical kernel,
together with lifts of a basis of the projection, is a basis of I.
Its block-triangular determinant gives the determinant formula.

Joint normalization is intrinsic. For any integer source basis, take
the least common multiple D of all pair denominators, then the gcd g
of all coordinates of D E_j of that basis. The resulting factor D/g
is unchanged by a unimodular source basis change, since it describes
the same finitely generated rational module. No individual source row
is divided by its own content.

## Minimum and root estimates

Choose two independent vertical vectors u,v of norms at most
lambda_2(K0), and a shortest nonzero projection p. Lift p to a vector
z in I. Subtract integer multiples of u,v so that its vertical
component lies in their centered parallelogram. That component then
has norm at most (norm(u)+norm(v))/2<=lambda_2(K0). The adjusted
lift has norm at most lambda_1(P0)+lambda_2(K0), and with u,v gives
three independent vectors. This proves the lambda_3 bound. It does
not require u,v to be a basis of the whole vertical kernel.

The determinant of the adjusted lift is already nonzero, or adding
at least one of u,v makes it nonzero: the projection p is nonzero,
and a nonzero linear determinant functional cannot kill two independent
vertical vectors. The extra norm is at most lambda_2(K0), proving
the stated escaping-row bound.

For the closing application, both affine values at M are divisible
by 2^V. A nonzero pair determinant prevents them from vanishing
simultaneously at any M. A nonzero integer value has absolute size
at least 2^V, whereas each is bounded by the total four-coordinate
norm times max(1,abs(M)). This is the sole integrality step.

An equivalent sufficient input is a cofinal saving for lambda_3(I):
three independent rows of norm <=B supply an escaping row of norm
<=2B. To verify this, a linear subspace of singular 2 by 2 matrices
has dimension at most two. Indeed, send one nonzero rank-one element
to diag(1,0) by invertible row and column changes. Any other element
then has bottom-right entry zero, and its off-diagonal product is
zero. In a linear subspace this forces one off-diagonal coordinate
identically zero, leaving dimension at most two. If three chosen
rows and all their pair sums were singular, the determinant quadratic
would vanish on their entire span, contradicting this bound.

## What the index cannot supply

For an integer M>0, odd g>0 and N=2^v, consider

    J_M(N,g)={(a,g b): a+M g b=0 mod N}.

It has index Ng and contains (-gM,g). Every vector independent of
this root vector has a nonzero value divisible by N, hence norm
at least N/max(1,M). At least one vector in any independent pair
is such a vector. Therefore its second minimum obeys that lower
bound. Exact index and a short first vector cannot supply a saving
for the second minimum. This module is a countermodel to that generic
inference, not a claimed actual partial-Pade image.
