---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/height_escape
desc: |
  Independent short kernel vectors give an escaping vector at full
  covolume cost. In a unimodular coordinate system whose first coordinate
  is the natural-target value, primitive subspace height pays its binary
  divisor. Six literal-ramp kernels fail the resulting sufficient bound.
tags: []
sources: []
created: 2026-10-21T04:48:36Z
updated: 2026-10-21T04:48:36Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/signed_cofactor_elimination/height_escape

***

This source test seeks a simultaneous small value and nonvanishing for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|integer auxiliary criterion]].
It complements the signed-cofactor attempt. The deductions below are
author-recorded by Plasma AI; the source product bound is consumed at its
recorded claims-checked, proof-unverified standing. No uniform H1 height
bound is supplied.

## Escape costs the full product bound

Fix \(D<M\). Let \(z\in\mathbb Z^{2D+2}\) list the coefficients of
integer polynomials \(P,Q\) of degrees at most \(D\). Let the full-row-rank
integer matrix \(E\) encode the independent equations

\[
QF-P=0\pmod{X^M},\qquad V=\ker_{\mathbb Q}E.
\]

For a fixed natural seed \(n\), define the integer linear functional

\[
\ell_n(z)=3^D\bigl(P(2/3)+(n+1)Q(2/3)\bigr).
\tag{1}
\]

Natural realization gives \(2^M\mid\ell_n(z)\) on \(V\cap\mathbb Z^{2D+2}\).
Suppose \(V\not\subseteq\ker\ell_n\). At the eligible companion
orders \(D=r,M=2r-1\), this properness follows from the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|exact-error companion]].
For other orders it is a separate hypothesis, not a dimension count.

Write

\[
\Delta_E=\frac{\sqrt{\det(EE^{\mathsf T})}}
 {\gcd(\text{maximal minors of }E)}.
\]

[[../library/bombieri_vaaler_1983_siegel_lemma/_index|Bombieri--Vaaler's Theorem 2]]
gives \(\dim V\) independent integer vectors in \(V\) whose sup-norm
product is at most \(\Delta_E\). They span \(V\) over the rationals,
so at least one escapes \(\ker\ell_n\). Each nonzero integer vector
has sup norm at least one, so the escaping vector has norm at most
\(\Delta_E\). This does not give the exponent \(1/\dim V\) for that
particular vector, and does not assert an integral basis.

Since \(\sum_{j=0}^D2^j3^{D-j}=3^{D+1}-2^{D+1}\), a sufficient
contradiction would be

\[
(n+2)(3^{D+1}-2^{D+1})\Delta_E<2^M.
\tag{2}
\]

This valid implication consumes the full covolume, not the ordinary
shortest-vector bound. H1 has not been shown to force (2).

## Making the signed value a coordinate

There is an elementary constraint on an attempted improvement by integral
coordinate change. Let \(W\subseteq\mathbb Q^N\), let
\(\Lambda=W\cap\mathbb Z^N\), and assume its first-coordinate functional
is nonzero and takes values in \(m\mathbb Z\), with \(m\geq1\).
Then the Euclidean norm \(\mathcal H(W)\) of its primitive Pluecker
coordinates satisfies

\[
\mathcal H(W)\geq m.
\tag{3}
\]

Indeed take an integer basis matrix for \(\Lambda\). Saturation means
that the gcd of its maximal minors is one; this follows by extending a
basis of this primitive sublattice to an integer unimodular basis, or
equivalently from its Smith normal form. Its nonzero first row extends
to a set of independent rows. The resulting nonzero maximal minor
contains a row divisible by \(m\), so its absolute value is at least
\(m\). It is already a coordinate of the primitive wedge, proving (3).

The row (1) is primitive: among its \(P\)-coefficient weights are the
coprime integers \(3^D,2^D\). Complete it to a unimodular coordinate
matrix \(U\). For \(W=UV\), unimodularity identifies its saturated
integer lattice with \(U(V\cap\mathbb Z^{2D+2})\). Equation (3) with
\(m=2^M\) gives

\[
\mathcal H(UV)\geq2^M.
\tag{4}
\]

Thus a generic escape upper bound proportional to this subspace height,
with multiplier at least one, cannot certify a nonzero first coordinate
of absolute value below \(2^M\). This is a limitation of that source
application, not a lower bound on every coefficient-height construction.

Dividing the first coordinate by \(2^M\) does not remove the issue. The
new lattice is saturated: any integer vector in the new rational
subspace maps back to an integer vector of \(UV\) when its first
coordinate is multiplied by \(2^M\). The desired nonzero first
coordinate now has to be smaller than one. The primitive subspace height
is at least one, so a bound of the same form again misses the strict
threshold. A different adelic estimate needs its full local accounting;
it is not supplied by this coordinate change.

## Exact finite source test and disposition

The checker constructs \(E\) for the literal ramp
\(F=X^5+3X^{12}+9X^{20}+\cdots\), with \(M=2D-1\). Each listed
kernel has dimension three. Even after optimistically dropping \(n+2\),
every displayed test of (2) fails:

| \(D\) | \(M\) | \(\Delta_E^2\) | Bits of the squared bound | Bits of \(2^{2M}\) |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 15 | 242 | 37 | 31 |
| 12 | 23 | 5324 | 54 | 47 |
| 16 | 31 | 1849264 | 75 | 63 |
| 22 | 43 | 566783880 | 102 | 87 |
| 24 | 47 | 2512096153 | 111 | 95 |
| 32 | 63 | 574790815129435 | 154 | 127 |

The maximal-minor contents are retained with the exact inputs, and
recomputed from Smith normal form; the Gram determinant is recomputed
independently. The ramp has positional H1, with no natural decoder
asserted. These six failures are not an asymptotic theorem or a lower
bound on an optimal auxiliary, and they cannot refute an estimate using
natural H1 specifically.

**Post-mortem.** Escape is available under properness, but the source's
guaranteed cost is larger than the ordinary shortest-vector cost. The
tested literal kernels do not meet the resulting criterion, and the
coordinate-change repair pays the target's divisor in subspace height.
No new H1 bound on the original covolume, or structure-specific escaping
vector, is established. A larger census or a claim of nonvanishing alone
would not discharge that missing estimate. This leaves signed,
common-natural-orbit cancellation as an open obligation; it supplies no
new proof of G1-K.
