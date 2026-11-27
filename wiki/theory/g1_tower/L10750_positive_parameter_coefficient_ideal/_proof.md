---
name: theory/g1_tower/L10750_positive_parameter_coefficient_ideal/_proof
desc: "Complete author argument with exact source, content, parameter and scope conditions."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# theory/g1_tower/L10750_positive_parameter_coefficient_ideal/_proof

***

Use [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|the native positive definite pencil]] and [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/source|its full original-source definitions]].

The complete parameter reduction keeps the original source X throughout and prices its entire coefficient content. No finite positive realization is substituted for xi.

Put b=32/27 and beta=c1/|c0|=7*2^28/(17*3^16). For coprime integers
S,T>=0, not both zero, define

    H_N(X;S,T)=(w_(a+i+j) B_(a+i+j)(X)
                         [S+T b^(a+i+j)])_(i,j<N).

For comparison with the degree-one reciprocal construction, put
ell_k=c0 r^E_k q^binom(k,2)z0^k and u_k=f_k/ell_k-1=-beta b^k.
When S>0, its parameter is A=T/(beta S), and

    -(1-Au_k)/ell_k=(-1/c0)z0^(-k)w_k(1+A beta b^k).

Multiplying a moment by a fixed nonzero scalar times a geometric
progression only multiplies the determinant by a rational scalar.
Thus the S>0 family gives exactly the same primitive original polynomials
as this degree-one reciprocal construction at tail length one. The
endpoint S=0 is also retained as a native-pencil control. This comparison
does not identify higher-degree reciprocal weights with this family.

Let G_N(X;S,T) be the integer polynomial obtained by clearing all rational
denominators of det H_N and dividing by the gcd of all its coefficients
in X,S,T. No factor depending on S,T is silently discarded. It has
degree N in X and is homogeneous of degree N in S,T. For a primitive
parameter direction set

    g_N(S,T)=gcd_j [X^j]G_N(X;S,T),
    P_(S,T)(X)=G_N(X;S,T)/g_N(S,T).

### The root guard holds for every nonnegative rational parameter

Write the native pencil as XU+V, where U,V are positive definite by the
retained total-positivity argument and its published premise. With
D=diag(1,b,...,b^(N-1)),

    H_N(X;S,T)
      =X[SU+T b^a DUD]+[SV+T b^a DVD].              (P1)

Both bracketed matrices are positive definite for S,T>=0, S+T>0.
Therefore every X-root is negative real, the degree is N, and the
primitive coefficient norm equals P_(S,T)(1). This guard holds for all
binary defect words and all N at a>=1, not merely the numerical instances.

In fact every coefficient of G_N in X,S,T is strictly positive. To see
this, take square-root factorizations of the four positive definite
matrices U,V,b^a DUD,b^a DVD and apply Cauchy--Binet to their concatenated
columns, with scalar weights SX,S,TX,T. The determinant is a sum of
squares times these monomials. For each prescribed allocation of N
columns among the four groups, independent columns can be chosen:
each group spans the whole N-dimensional space and so extends any
proper previously selected span. Thus each allowed mixed coefficient
is positive. This proves the sign statement without assuming a
simultaneous diagonalization of U and V.

### An exact bound for all parameter-specialization content

Write G_N=sum_j X^j q_j(S,T), with q_j homogeneous of degree N.
For any pair j,k with nonzero homogeneous resultant R_jk, the content
g_N(S,T), at a coprime integer pair, divides |R_jk|. Here is the full
integrality argument. The Sylvester map from two degree-(N-1) forms
times q_j,q_k to degree-(2N-1) forms has determinant R_jk. Its adjugate
expresses R_jk times each monomial of degree 2N-1 as an integer
combination of q_j,q_k. After evaluation, g_N divides both
R_jk S^(2N-1) and R_jk T^(2N-1); coprimality gives the assertion.
Taking the gcd of several nonzero resultants improves the bound.
This argument covers rational parameters at infinity as well as finite
ones. It does not require the parameter to be an integer A.

The nonzero-resultant hypothesis is essential. A common projective
factor of all the q_j would invalidate the constant bound and must
be retained. No all-order absence of that factor is asserted here.

For the Thue-Morse word at a=1 and N=2,4,6,8, the complete exact
bivariate determinants have nonzero resultant bounds whose factors
away from 2 and 3 are exactly 5^(N^2). Consequently no other prime can
occur in g_N. This is an exhaustive statement about every coprime
parameter at these four orders, not a sample of parameters.

The remaining 2-, 3- and 5-adic coefficient ideals were resolved on
both projective charts S=1,T=z and S=pz,T=1. At a residue cell,
substitute z=a+p^ell u, remove the common coefficient power of p, and
take the gcd over F_p of the resulting X-coefficient polynomials in u.
A nonroot residue has a constant exact content valuation; common roots
are subdivided. The nonzero resultant bounds make the subdivision
finite. The retained leaves are disjoint and cover both full charts.
Their exact maxima are:

| N | max v2(g_N) | max v3(g_N) | max v5(g_N) |
| --- | --- | --- | --- |
| 2 | 79 | 38 | 2 |
| 4 | 159 | 74 | 4 |
| 6 | 279 | 134 | 6 |
| 8 | 439 | 218 | 8 |

At these orders the maxima can be written 5N^2+10N+39, 3N^2+26,
and N. The formulas are not extrapolated to other orders. More sharply,

    v5(g_N(S,T))=N if 5 divides S+T, and 0 otherwise.   (P2)

The complete residue leaves, not only these maxima, are retained.
Independent local maxima can be attained simultaneously by CRT and
division by an integer coprime to the local moduli; that division
preserves the projective residues and gives a primitive pair. This
attainability says nothing about its source contact or real price.

### The price does not disappear under primitive division

For these same four orders the endpoint identities are exact:

    G_N(X;1,0)=3^(3N^2) P_native(X),
    G_N(X;0,1)=2^(5N^2) P_native(X).

All mixed coefficients are positive. Hence

    G_N(1;S,T) >= ||P_native||_1
                    [3^(3N^2) S^N+2^(5N^2) T^N].     (P3)

This is strict for S,T>0. If g_odd is the odd part of g_N, the exact
primitive gain at the full source is

    gain(P_(S,T))
      =[v2(G_N(xi;S,T))-log2 G_N(1;S,T)
                                +log2 g_odd(S,T)]/N.  (P4)

The binary part of the content cancels identically from (P4). It
cannot itself buy a better source-to-norm ratio. Odd content can buy
one, but its parameter height in (P3) remains payable. For the retained
orders, (P2) and the ternary classification give the unconditional
parameter bound g_odd<=3^(3N^2+26)5^N. This does not bound the binary
source contact uniformly in the parameter.

### A uniform source-contact cap fails: certified Hensel branches

Let F_N(S,T)=G_N(xi;S,T), with coefficients in Z_2 and the same one
formal infinite source. The complete two-chart residue analysis now
uses this single homogeneous polynomial instead of its X-coefficient
ideal. At each simple normalized root, Hensel lifting gives an actual
2-adic parameter root. Complementary cells have an exact constant
valuation. A finite precision of xi suffices to certify both facts:
divisibility and a unit derivative are open congruence conditions.

The numbers of certified projective Q_2 roots at N=2,4,6,8 are
respectively 2,4,6,6. The degree-eight case therefore does not have
eight rational 2-adic roots. The recorded root balls and complementary
valuation cells cover both projective charts, so an unlisted rational
2-adic root is excluded at each of these orders.

More explicitly, on a root chart write z=a+2^d u and normalize by
2^b0. The normalized polynomial has an integral simple root u_* in
the certified residue class u=r modulo two. For rational parameters
in that same residue class,

    v2 F_N(S,T)=b0+v2(u-u_*),                         (P5)

The divided difference between u and u_* is a unit on this residue
class, so the displayed equality holds even when the other coefficients
are not all even. The projective denominator is also a binary unit. Chart zero uses
z=T/S with S odd; chart one uses z=S/(2T) with T odd. Thus contact
is exactly a positive rational approximation problem for finitely
many certified 2-adic roots, with the full content price still given
by (P4). Positive integer approximants exist to arbitrary binary
precision. This refutes a parameter-independent finite bound on
source contact at any of the four orders; it is not a supplier, since
the positive parameter sizes grow.

The rationality of the certified parameter roots is not decided. An
exact positive rational root would give a guarded annihilating
polynomial for this calibrated xi and must be allowed as a separate
possibility. Formula (P4) is used for finite nonzero values; the
retained evaluations all resolve such values exactly.



## Exact certificate reduction and computational scope

The finite claims use the following reproducible certificate construction.
For each N in{2,4,6,8}, with a=1 and epsilon_k=popcount(k) mod2, form
every rational affine entry for both parameter coefficients. A single
row-denominator clears both coefficients before any determinant is taken.
Fraction-free elimination gives det H_N(X;1,t) at t=0,...,N. Exact finite
differences interpolate each X coefficient in t; homogeneity restores S.
All divisions are checked, and extra parameter directions are compared
against freshly formed determinants and independent rational evaluations.
The gcd of every bivariate coefficient gives G_N.

Integer Sylvester resultants of q_N and every q_j, j<N, give a nonzero
constant bound whose remaining factor after removing 2 and 3 is 5^(N^2).
For each supported prime the two projective charts are subdivided as above.
Each leaf stores its chart, residue, modulus and claimed content valuation.
The checking leg proves disjointness and full measure in each chart. After
substituting the entire leaf into every coefficient form modulo p^(v+1),
all coefficients are divisible by p^v, all nonconstant residual
coefficients vanish, and at least one constant residual coefficient is a
unit. This proves the exact valuation for every point of the cell.
The maximum valuations and the quinary residue rule then follow from the
complete finite partition, not from sampled representatives.

For source contact, the source series is evaluated modulo a retained
power 2^H, with the first omitted deposit valuation at least H. Each simple
root cell has a coefficient-divisibility certificate and a unit derivative
for the full source polynomial. Hensel's lemma gives exactly one root in
that cell. Every complementary cell has a constant exact valuation
certificate. Disjointness and full chart coverage show that the root list
is complete. A separate replay uses97 more source digits and reconstructs
each normalized root and complementary valuation certificate.

The portable evidence regenerates these exact coefficient matrices and
certificates from the specified source and orders, then checks them. It
does not trust saved output. Thus the finitely many orders support all
rational parameter directions at those orders through the proved finite
reduction. They give no assertion at another order or defect word.
