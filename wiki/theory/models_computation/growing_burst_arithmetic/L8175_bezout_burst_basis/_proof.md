---
name: theory/models_computation/growing_burst_arithmetic/L8175_bezout_burst_basis/_proof
title: "Proof of L8175"
desc: "Author proof with all source, content and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# Proof of L8175

***

## Native identity and the matrix

For one positive odd original, write n_i+1=2^{k_i}v_i and
n_{i+1}=(3^{k_i}v_i-1)/2 with exact even-tail valuation one.
Then

\[
2^{1+k_{i+1}}v_{i+1}=3^{k_i}v_i+1,
\qquad X+\sum_{j<h}U_j=2^D v_h.
\]

Every partial identity is required, with its exact valuation. The matrix
construction below works for every label tape; using it on an orbit also
requires these native guards. A separate positive CRT realizer for each finite
length is not an infinite positive original.

For 0<=i<=i+l<h put

\[
G_{i,l}=\gcd(U_i,\ldots,U_{i+l})=2^{a_i}3^{b_{i+l}}.
\]

The two gcds of length l are respectively P_0 G_{i,l} and Q_0 G_{i,l},
where P_0=3^{k_{i+l}} and Q_0=2^{1+k_{i+1}}. These Bezout pairs satisfy
cP_0+d_0Q_0=1 and have both coefficients nonzero:

| P_0 | Q_0 | c | d_0 | l1 norm |
| --- | --- | --- | --- | --- |
| 9 | 8 | 1 | -1 | 2 |
| 9 | 16 | -7 | 4 | 11 |
| 27 | 8 | 3 | -10 | 13 |
| 27 | 16 | 3 | -5 | 8 |

Start with coordinate rows R_{i,0}. Recursively set
R_{i,l}=cR_{i,l-1}+d_0R_{i+1,l-1}. Its value on U is G_{i,l},
and its l1 norm is at most 13^l. The h rows R_{0,l} form B. Its
l-th row is supported on columns 0,...,l, with nonzero last coefficient,
since every d_0 used along that diagonal is nonzero. Thus B is invertible
and lower triangular. Since a_0=0, its values are exactly 3^{b_l}, so

\[
\frac{\prod_{j<h}U_j}{\prod_{j<h}(BU)_j}=2^{\sum_{j<h}a_j}.
\tag{1}
\]

## Primitive product and all form heights

The first offset is a power of three and the last is a power of two;
therefore gcd(z)=1. All displayed form values are nonzero. The finite-place
systems are unimodular. Cancellation in the product over infinity, two and
three gives

\[
P=\frac{V/3^{v_3(V)}}{2^{D+\sum_{j<h}a_j}}.
\tag{2}
\]

This uses the exact final valuation D, not divisibility alone. The offset
basis does not alter the finite-place forms.

Take the union of all coefficient rows. It contains d coordinate rows, one
total-sum row, and at most h-1 additional basis rows, hence at most R=2h+1
rows. Its joint determinant height is the product, over all places, of the
largest absolute full minor. Integer coefficients and the coordinate minor
one make every finite-place maximum one. At infinity, expansion of a
minor bounds it by the product of its row l1 norms. The total-sum row costs
d and the basis rows cost at most 13^I. Thus

\[
\mathcal H_{\mathcal L}\le d13^I.
\tag{3}
\]

The product of the determinants of the local systems is
Delta=|det B|>=1. It is generally not one. The product of their local
maxima at z is Y=3^K V: this dominates the new infinity values and the
primitive unimodular finite systems have maximum one.

For completeness write S=log P and T=log Y. When P<1, set
log Q=T-S/d. Put p_{i,v}=log|L_{i,v}(z)|_v and S_v=sum_i p_{i,v}.
Choose weights c_{i,v}=(p_{i,v}-S_v/d)/log Q at every place.
Their sum at each place is zero, and their summed local maxima are
(T-S/d)/log Q=1. The local twisted maximum is exp(S_v/d), so the
resulting twisted height is exp(S/d). Hence with
delta=-S/(dT-S) in (0,1),

\[
H_Q(z)=P^{1/d}=Q^{-\delta}
\le\Delta^{1/d}Q^{-\delta}.
\]

Since Y>=9^h and 13<9^2, one has
Y^{2h+1}>d13^I. This proves the joint-height threshold with R=2h+1
as an upper bound for the number of forms. Also
Q^delta=P^{-1/d}>d precisely when P<d^{-d}.
Finally D>=3h and sum a_j>=3I, whereas core_3(V)<=V. The quadratic
exponent beats d log_2 d for each fixed V. Both entry inequalities therefore
hold eventually on any hypothetical fixed-source tape of this class.

These are elementary parameter calculations for the large-Q regime of
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse--Ferretti's fixed-data Theorem 2.1]],
printed pages 519--520. Its proof is not reconstructed here. The forms,
dimension and weights vary with h; there is no application of its conclusion
uniformly across those data.

## What direct exceptional restriction costs

All basis values satisfy (BU)_j=3^{k_{j+1}}(BU)_{j+1}. The offsets
lie on a rational line. On the plane with free X write U_j=U_j(word) Z,
where the actual Z=1. With C=sum U_j the conductor is X+CZ.
The natural two-dimensional systems are (X,Z) at infinity and three,
and (X+CZ,Z) at two. Their product is exactly

\[
P_{\rm restricted}=\frac{\operatorname{core}_3(V)}{2^D}
                  =P\,2^{\sum a_j}.
\tag{4}
\]

In coordinates (V,Z), the conductor is 3^K V+CZ. One has 0<C<3^K:
indeed C/3^K is the finite real completion sum, whose original-coordinate
recursion is c_i=(5+8c_{i+1})/9 or (19+16c_{i+1})/27. Starting with
terminal c_h=1 yields c_0<5, and C/3^K=(c_0-1)/2^{k_0}<1.
Its joint form height is 3^K. The point (V,1) is unchanged with h;
a finite cover can always contain its line. Neither (4) nor a count of
exceptional spaces restricts that compatibility.

Returning to the full original gives

\[
3^K n_0+(3^K+2^{k_0}C)=2^{D+k_0}v_h.
\tag{5}
\]

The initial odd-run price has not disappeared. Earlier versions of (5)
remain necessary. This calculation concerns this direct restriction, not
all possible exceptional-space arguments.

## Arbitrary conductors and controls

For arbitrary positive offsets, the same overlapping-gcd recursion uses
coprime quotients and nonzero Bezout coefficients. It still gives an
independent triangular basis, but the bound 13 is unavailable. Full content,
actual row norms and determinant heights must then be paid.

Finite checks include every binary interior of lengths one through eight,
constant, alternating and Thue--Morse tapes through h=64, actual prefixes
from 27 and long Mersenne sources, and primitive short-chain fixtures.
The generic construction also enters large Q on the positive 3x-1 cycles
through 5 and 17 and the 5x+1 cycles through 13 and 17, using their actual
shifted coordinate (q-2)n+c. Entry alone is therefore no termination
criterion. Positive ternary source separation is the missing step.
