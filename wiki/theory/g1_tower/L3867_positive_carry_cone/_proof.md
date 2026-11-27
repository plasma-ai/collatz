---
name: theory/g1_tower/L3867_positive_carry_cone/_proof
desc: Positive lattice minima separate nonnegative rational sources, and exact signed identities retain every scalar and complementary-output price.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3867_positive_carry_cone/_proof

## The fixed rational boundary

Put M=2^V. If x=p/q>=0 is reduced with q odd, then pA+qB is a positive
multiple of M for every positive cone pair. Hence H_V>=M/(p+q).
For p>0 choose a positive A congruent to M*p^(-1) modulo q in the interval
(M/(p+q)-q,M/(p+q)], possible once M is sufficiently large. For q=1 the
congruence imposes no restriction. Put B=(M-pA)/q. Then B is a positive
integer and

    M/(p+q)<=H_V<=M/(p+q)+max(p,q).

When p=0, reduction gives q=1 and H_V=M. These bounds prove the rational
limit. For a positive integer u, put H=ceil(M/(u+1)), A=H and B=M-uH.
The condition M>u(u+1) gives 1<=B<=H, attaining the lower bound exactly.

## Irrational and negative rational sources

The lattice

    Lambda_V(x)={(A,B) in Z^2: Ax+B=0 modulo M}

has determinant M. If x is 2-adically irrational, its shortest nonzero
Euclidean vector has length ell_V tending to infinity. Otherwise a bounded
integer vector would recur at arbitrarily large V and satisfy Ax+B=0 in
Z_2. A=0 would force B=0, so such a vector would make x rational.

Choose a shortest vector v, which is primitive in the lattice, and complete
it to a basis v,w. Subtract a multiple of v from w to make its parallel
component at most ell_V/2 in absolute value. Its perpendicular component is
M/ell_V. Since w is no shorter than v,

    ell_V^2<=(2/sqrt(3))*M,
    |w|<=(2/sqrt(3))*M/ell_V.

The fundamental parallelogram gives covering radius
R<=(|v|+|w|)/2=O(M/ell_V). A lattice point within distance R of
(R+1,R+1) has positive integer coordinates and maximum at most 2R+1.
Therefore H_V/M tends to zero.

If x=p/q<0 with q>0 odd, the fixed vector (q,-p) is strictly positive
and satisfies Ax+B=0 exactly. Its bounded height gives the same limit.
These cases exhaust Z_2 outside the nonnegative rationals and prove the
stated equivalence, even when gain is required only on a cofinal subsequence.

## Complete signed lifts and primitive scalar optimum

Fix the complete prefix q^P u+C=2^K v. For a cone pair A,B, the integer
q^P B-AC is divisible by 2^K. Thus

    lambda=A/q^P,
    mu=(q^P B-AC)/(2^K q^P)

have denominators supported only on divisors of q. They satisfy

    Au+B=lambda(q^P u+C)+mu*2^K
        =2^K(lambda*v+mu).                                (1)

There is also an exact original-source-atom lift

    lambda'=B/C, mu'=(AC-Bq^P)/(2^K C),
    Au+B=lambda'(q^P u+C)+mu'*(2^K u).

These latter denominators are odd, but may have outside primes. Neither
identity discards C or introduces a new bank. The extra atom has its full
2^K price. In an original unit-toll expansion, a signed atom
sigma*2^b*q^p supplies 2^K with coefficient sigma*2^(K-b)*q^(-p).
If it is assigned to an output, its opposite correction remains in the
complementary output. This is a rational signed identity, not a disjoint
integer allocation or a claim about global source ranks.

For either lift let D clear both coefficient denominators. It is odd and
the evaluated pair is (DA,DB), whose full gcd is D*gcd(A,B). With
g=gcd(A,B), the primitive integer L=(Au+B)/g satisfies

    v2(L)>=K-v2(g)=V,
    0<L<=max(A,B)*(u+1)/g=M_scalar*(u+1).

Every denominator prime and the full common factor are thus paid.
A minimizer for H_K has no common odd factor: dividing one out preserves
the congruence and strictly reduces its height. Its scalar gain is exactly
K-log2 H_K, because its common power of two cancels equally from V and
log2 M_scalar. For any other pair divide its common odd factor h first.
Its primitive gain is K-log2(max(A,B)/h), at most K-log2 H_K.

## The complementary output has its own price

Write Au+B=2^K m and z=2^K v. Then

    (Au+B,z-Au-B,-z)=2^K*(m,v-m,-v).

Its complete gcd is 2^K times the gcd of the latter triple. Dividing the
whole relation gives precisely the same primitive coordinates, including
every remaining outside cofactor. Therefore the binary precision K in the
scalar comparison is not a free K-unit gain in this output norm. A zero
coordinate is an invalid three-term comparison and is rejected.

## Controls and integrality

The cone arithmetic and identities also hold for negative toll and for q=5.
In the latter source chart y=3x+1, both endpoint banks must retain
2^d u=1 modulo three; the finite checker imposes that condition. For negative
toll the chart is y=x-1 and C keeps its sign. On the control cycles the
optimal complementary output can be zero. Adding a constant requires its
opposite signed correction and yields no uncharged norm gain.

For one ordinary positive integer u, the rational boundary proves a finite
gain ceiling. Applying an unbounded cone estimate to an alleged H1 word
would contradict its positive integer realization, but proving that estimate
requires additional arithmetic of the nested word. The lattice determinant
alone supplies none. No solution or weaker-keystone classification of L527
is claimed.
