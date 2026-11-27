---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/integral_splitting
title: "Integral splitting retains an index, not the marked word"
desc: |
  Denominator one is exactly integral diagonalization of affine monodromy.
  Its centralizer contains the polynomial order with index equal to the
  original gcd. An infinite family of unmarked split matrices has no
  relation with the determinant margin, as no full-size modulus in its
  cells has one; ordinary cut-projector products stay linear.
tags: []
sources: []
created: 2026-10-21T02:53:09Z
updated: 2026-11-25T14:15:46Z
---

# Integral splitting retains an index, not the marked word

***

This author-recorded argument by Plasma AI tests an exact-integrality
supplier for the [whole-conductor relation](./_index.md), a target the
route's [post-mortem](../post_mortem.md) retires as a link. The
proposed supplier fails after forgetting the ordered word, even with a
small integral eigenbasis. By itself it does not refute the relation
target on actual positive integral words. No field, integral-closure,
or independent verification assertion is used.

## Two integral indices

For a positive exponent word \(w=(e_0,\ldots,e_{K-1})\), put

\[
 A=\sum_i e_i,\quad E_j=\sum_{i<j}e_i,\quad
 \rho=\sum_{j<K}2^{E_j}3^{K-1-j},\quad
 \alpha=3^K,\quad \delta=2^A,\quad D=\delta-\alpha.
\]

Here \(D\ne0\). Retain a forcing sign \(c\in\{1,-1\}\), and form

\[
 B_e=\begin{pmatrix}3&c\\0&2^e\end{pmatrix},\qquad
 M=B_{e_{K-1}}\cdots B_{e_0}
   =\begin{pmatrix}\alpha&c\rho\\0&\delta\end{pmatrix}.
                                                               \tag{1}
\]

Direct multiplication gives the displayed prefix sum, including its
order. Write \(x=c\rho/D=a_0/q\) in lowest terms, with \(q>0\), and
let \(g=\gcd(D,\rho)\). Then \(q=|D|/g\), the same denominator as
in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|complete
carrier's original ideal quotient]].

The primitive integral generators of the eigenlines are \((1,0)\)
and \((a_0,q)\). Their sum has index \(q\) in \(\mathbb Z^2\).
Consequently \(M\) is integrally diagonalizable if and only if \(q=1\).
Necessity follows because any integral eigenbasis uses these primitive
generators, up to signs and order. For sufficiency,

\[
 S(x)=\begin{pmatrix}1&x\\0&1\end{pmatrix},\qquad
 S(x)^{-1}MS(x)=\operatorname{diag}(\alpha,\delta).             \tag{2}
\]

Equivalently, the spectral projector

\[
 P=(M-\alpha I)/D=\begin{pmatrix}0&x\\0&1\end{pmatrix}         \tag{3}
\]

is integral precisely when \(q=1\). This is an exact use of denominator
one, not a bound on the original conductor.

In eigenvalue coordinates, the polynomial order is

\[
 R=\mathbb Z[M]=\{(r,s)\in\mathbb Z^2:D\mid s-r\}.
                                                               \tag{4}
\]

Polynomial values at \(\alpha,\delta\) differ by a multiple of \(D\).
Conversely, \(r+(s-r)(T-\alpha)/D\) realizes every pair in (4).
Thus \(R\) has index \(|D|\) in \(\mathbb Z^2\); the largest ideal
of \(\mathbb Z^2\) it contains is \(D\mathbb Z\times D\mathbb Z\).

Commutation with \(M\) shows that its integral centralizer consists of

\[
 \begin{pmatrix}r&x(s-r)\\0&s\end{pmatrix},
 \qquad r,s\in\mathbb Z,\quad q\mid s-r.
\]

Indeed the lower-left entry must be zero, and the upper-right entry
\(t\) satisfies \(Dt=c\rho(s-r)\). In eigenvalue coordinates this is

\[
 C=\{(r,s)\in\mathbb Z^2:q\mid s-r\},\qquad [C:R]=g.          \tag{5}
\]

The additive quotient \(C/R\) is cyclic of order \(g\), via
\((r,s)\mapsto(s-r)/q\pmod g\). It is not a quotient ring by an
ideal: when \(g>1\), the proper subring \(R\) contains the identity
of \(C\), so cannot be its ideal. Nor has a map from this auxiliary
order to the rank-\(K\) carrier been constructed.

At \(q=1\), the centralizer is \(\mathbb Z^2\) while the polynomial
order still has index \(|D|\). The integral involution \(I-2P\)
is therefore not an automatically available binomial in the original
quotient. Its existence has no supplied exponent vector \((u,v)\).
Using the larger order without its index would lose the original
conductor information that (5) records.

## A quantitative counterfamily to the unmarked supplier

The tested extension asks whether \(q=1\), a positive integral fixed
point, and a small integral splitting, with \(K<A<2K\), imply

\[
 2^u3^v=\sigma\pmod {|D|},\quad \sigma\in\{1,-1\},\qquad
             0<|Av+Ku|\le3AK/4.                             \tag{6}
\]

This extension is false. The following elementary relation bound makes
the failure quantitative. For any \(g>1\) dividing positive \(D\),
if a signed relation has \(0<N=|Av+Ku|\le AK\), then

\[
                  \log_2 g<(A+N/K)/2+1.                      \tag{7}
\]

For completeness, invert the relation to make its determinant positive,
then add a multiple of \((A,-K)\) to obtain \((r,s)\) with
\(0\le r<A\) and \(As+Kr=N\). Put \(L=(A+N/K)/2\).
If \(r\le L\), clear denominators in the relation represented by
\((r,s)\). Since \(3<2^{A/K}\), both resulting positive integers
are at most \(2^L\): for \(s\ge0\) their nonconstant product is
at most \(2^{N/K}\), and for \(s<0\) the two bounds are
\(2^r\) and \(2^{r-N/K}\). If \(r>L\), use
\((r-A,s+K)\) instead. The two bounds are then \(2^{A-r}\)
and \(2^{A+N/K-r}\), again at most \(2^L\). Their difference
or sum is a nonzero multiple of \(g\). Unique factorization prevents
equality of the two integers, since \(N>0\). Their sum is strictly
below \(2^{L+1}\), proving (7). For \(\sigma=1\), the final
constant 1 can be omitted. This is a consumer of a supplied relation,
not a means of extracting it.

For every \(n\ge9\), set

\[
 K=n,\quad A=2n-1,\quad D=2^{2n-1}-3^n,\qquad
 M_* =\begin{pmatrix}3^n&D\\0&2^{2n-1}\end{pmatrix}.           \tag{8}
\]

It has fixed point 1, denominator one, and integral conjugator \(S(1)\)
of height 1. Its formal numerator is \(D\), so its formal original
gcd is all of \(D\). For \(n\ge5\),
\(3^n<2^{2n-2}\): check \(243<256\), then multiply the ratio
by \(3/4\). Thus \(D>2^{A-1}\). For \(n\ge9\), \(A>16\), so

\[
                    \log_2D>A-1>7A/8+1.                     \tag{9}
\]

Equations (7) and (9) exclude every relation (6). This is an infinite
counterfamily with a proved determinant obstruction, not a finite
search for relations.
The obstruction (9) concerns only the cell: modulo the same \(D\), an
actual survivor in these cells, whose gcd is all of \(D\), would have
no relation (6) either. The family therefore shows that (6) is
unavailable at full gcd, not that a marked word would supply it; the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|full-conductor
comparison]] proves the same at every positive cell with
\(A\ge88+112\log_2K\).

These matrices are not claimed to be word matrices (1). Such a
factorization would make 1 an integral periodic point with the
prescribed exponents. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integer-entrance
proof]] shows that each prescribed intermediate value is then an odd
integer and each exponent its exact valuation. Starting at 1 forces
every exponent to be 2, contrary to \(A=2K-1\).

Replacing the upper-right entry of (8) by \(DX\), for any positive
integer \(X\), leaves (9) unchanged and gives conjugator height \(X\).
For instance \(X=(4^r-1)/3\), \(r\ge2\), can exceed any fixed floor,
while its actual odd-map successor is 1. Choosing \(n\ge X\) makes
the conjugator height at most \(K\). This does not assert the missing
word factorization, an actual-orbit product identity, or all itinerary
inequalities for these formal data.

Even matrix non-power is available in (8). If an integral matrix \(H\)
satisfied \(H^j=M_*\), \(j>1\), it would commute with \(M_*\).
In its rational eigenbasis the eigenvalues of \(H\) would have
\(j\)-th powers \(3^K,2^A\). Prime valuations force \(j\) to
divide both \(K\) and \(A\), whereas \(\gcd(n,2n-1)=1\).
Matrix non-power still cannot replace primitivity of the marked word.

## What ordinary marked products preserve

Keep the actual cyclic states \(x_i\), and put \(S_i=S(x_i)\),
\(P_i=\left(\begin{smallmatrix}0&x_i\\0&1\end{smallmatrix}\right)\).
The ordered unit-forcing equations give

\[
 S_{i+1}^{-1}B_{e_i}S_i=\operatorname{diag}(3,2^{e_i}),\qquad
 B_{e_i}P_i=P_{i+1}B_{e_i}.                                  \tag{10}
\]

The upper-right entry is exactly \(3x_i+c=2^{e_i}x_{i+1}\).
However,

\[
 P_iP_j=P_i,\qquad [P_i,P_j]=(x_i-x_j)E_{12},\qquad
              (P_i-P_j)(P_k-P_l)=0.                          \tag{11}
\]

Treating the \(x_i\) as indeterminates, every finite product and integer
linear combination of \(P_i,S_i,S_i^{-1},B_e\), with coefficients
independent of the \(x_i\), remains upper triangular with constant
diagonal and affine-linear upper-right entry. Multiplication proves
this by induction. Its ordinary trace and determinant contain no
orbit-coordinate information. More such products or commutators do
not create the proposed nonlinear constraint.

Transposes, scalar entry products, tensors, and selected minors lie
outside this closure. The [tensor-minor test](selected_tensor_minors.md)
checks one such repair; its original-gcd transfer fails separately.
Nothing here rules out all nonlinear operations on the marked word.

## Controls, costs, and the remaining implication

The exact small controls for (1)--(5) are:

| Word and forcing | \(D\) | Original \(g\) | \(q\) | \(x\) |
| --- | ---: | ---: | ---: | ---: |
| \((1,1,1,2,1,4)\), plus | 295 | 5 | 59 | \(149/59\) |
| \((1,2,2,2,2,2,2,2)\), plus | 26207 | 1 | 26207 | \(30581/26207\) |
| \((1,1,1,2,1,1,4)\), minus | -139 | 139 | 1 | 17 |
| \((2)\), plus | 1 | 1 | 1 | 1 |
| \((2)^5\), plus | 781 | 781 | 1 | 1 |

The carrier norm in the first row remains \(-295\). The gcd-one
control is not relabeled as modulus \(D\); the minus control lies
outside the positive plus domain; and repetitions are not primitive.
The construction has auxiliary rank 2, polynomial degree 1, and
splitting height controlled by the actual numerator and denominator
of \(x\), with no claimed uniform improvement. It has no hidden
bound on runs or on the original carrier rank \(K\). Formula (5)
retains every prime-power factor, as an index only.

The failure is that integral splitting alone permits arbitrarily large
split orders, while forgetting their factorization by the prescribed
unit branches. A sharper conjugator bound, centralizer unit, or ordinary
projector product cannot repair the counterfamily. Reopening requires
a quantitative operation on that marked factorization, with a proved
map or divisibility in the original carrier quotient. Neither (5) nor
(10) supplies that operation. The [exact evidence](evidence/_index.md)
checks the controls and finite matrix identities; the displayed proof
establishes the all-parameter failure of the unmarked extension.
