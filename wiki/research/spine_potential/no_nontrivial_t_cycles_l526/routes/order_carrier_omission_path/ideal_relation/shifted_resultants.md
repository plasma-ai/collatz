---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/shifted_resultants
title: "Integer orbit polynomials and the shifted-resultant gap"
desc: |
  Odd integer spacing bounds the real logarithm of a shifted-resultant
  ratio, but its reduced denominator has a quadratic logarithmic cost.
  Branchwise pair transport cancels the forcing constant. An exact
  original-gcd control defeats replacing unit forcing by its congruence.
tags: []
sources: []
created: 2026-10-20T21:18:39Z
updated: 2026-10-20T21:18:39Z
---

# Integer orbit polynomials and the shifted-resultant gap

***

This is an author-recorded attempt by Plasma AI at the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|whole-conductor
estimate]]. The identities and the scoped obstructions below are proved.
The proposed conductor inequality is unproved. No case of the original
positive integral complement is excluded by this argument.

## The proposed estimate and its exact domain

Keep the primitive word, original numerator, and original modulus

\[
 w=(e_i)_{i<K},\quad A=\sum_i e_i,\quad
 \Delta=2^A-3^K,\quad g=\gcd(\Delta,\rho).
\]

On the integral complement in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|combined
sketch]], \(g=\Delta>0\), \(K<A<2K\), and the rational orbit recovered
from the complete carrier consists of positive odd integers:

\[
 x_0=\rho/\Delta,\qquad 2^{e_i}x_{i+1}=3x_i+1.
\]

The positive-word sufficiency argument in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral
entrance proof]] justifies this use of integrality. Primitivity makes
the entries distinct: a repeated entry in the deterministic odd map
would give a shorter exponent period. No bound on runs, ranks, or
orbit height is inserted.

Let

\[
 P(T)=\prod_{i<K}(T-x_i),\qquad
 R(P)=\frac{\operatorname{Disc}(P)}
 {|\operatorname{Res}(P(T),P(T+1))|},\qquad
 B(P)=\left|\frac{P(-1)}{P(0)}\right|.
\]

The denominator of \(R\) is nonzero: two odd integers cannot differ
by 1. Put \(E=\log R\) and \(b=\log B\), with natural logarithms.
The candidate estimate is

\[
 \log g\le 2E+64\{\log(2AK)+b\}.                 \tag{1}
\]

The number 64 is a proposed effective budget, not an established
constant. The polynomial degree is \(K\); both the discriminant and
the resultant at the fixed shift 1 have root degree \(K(K-1)\).
With the shift also variable, the resultant is homogeneous of degree
\(K^2\), including its diagonal shift factors. No bounded-degree
resultant theorem is being assumed.

Direct multiplication gives

\[
 R=\prod_{i<j}\left(1-\frac1{(x_i-x_j)^2}\right)^{-1}.
                                                               \tag{2}
\]

Order the roots increasingly. Their gaps satisfy
\(x_{i+r}-x_i\ge2r\). For \(K\ge2\),

\[
 0<E\le\sum_{r=1}^{K-1}(K-r)
       \left[-\log\left(1-\frac1{4r^2}\right)\right]
 <K\left(\log\frac43+\frac16\right)<\frac K2.      \tag{3}
\]

For the middle bound use \(-\log(1-z)\le z/(1-z)\) for \(r\ge2\)
and \(\sum_{r=2}^{\infty}(4r^2-1)^{-1}=1/6\).
The last bound follows from \(\log(4/3)<1/3\). Also

\[
 0<b=\sum_i\log(1+1/x_i)\le\log(K+1),             \tag{4}
\]

by comparing the ordered positive integers with \(1,\ldots,K\).
For \(K=1\), \(R=1\); the actual trivial word is treated separately.

If (1) were proved, (3)--(4) would give
\(\log g<K+64\log(2AK(K+1))\). The qualified L328 input in the
combined sketch gives
\(\log g>K\log3-\log1024-14\log K\).
Thus only

\[
 (\log3-1)K<\log1024+14\log K+64\log(4K^2(K+1))    \tag{5}
\]

could remain. This forces \(K<65536\): use \(\log3-1>1/12\),
\(\log2<1\), and \(K+1\le2K\), then on
\(2^j\le K<2^{j+1}\), \(j\ge16\), compare
\(2^j>12[202+206(j+1)]\). It holds at 16 and persists on doubling.
The first logarithmic bound follows by integrating
\(2/(1-t^2)>2(1+t^2)\) from 0 to \(1/2\).
The qualified all-period floor stated in the combined sketch would
cover this finite remainder. Its source proof and computation, and
Rhin's source proof behind L328, retain their qualifications. This is
only an implication from the unproved (1).

## Complete branch transport

The exact branch identities are stronger than their reductions modulo
\(g\). For clarity keep a general forcing constant \(c\), writing
\(2^{e_i}y_i=3x_i+c\), where \(y_i=x_{i+1}\). Set

\[
 I_e=\{i:e_i=e\},\quad n_e=|I_e|,\quad
 P_e(T)=\prod_{i\in I_e}(T-x_i),\quad
 Q_e(T)=\prod_{i\in I_e}(T-y_i).
\]

Then

\[
 \prod_eP_e=\prod_eQ_e=P,\qquad
 3^{n_e}P_e((2^eT-c)/3)=2^{en_e}Q_e(T).           \tag{6}
\]

On the target every factor is monic over \(\mathbb Z\) and \(c=1\).
For a rational word, monicity over \(\mathbb Z\) cannot be presumed:
a rational root of a monic integer polynomial is an integer.

For any shift \(s\), define the ordered branch resultant

\[
 \mathcal R_{ef}(s)=
 \operatorname{Res}(P_e(T),P_f(T+s))
 =\prod_{i\in I_e,j\in I_f}(x_i+s-x_j).
\]

The individual pair identity is

\[
 3(x_i+s-x_j)=2^e y_i-2^f y_j+3s.
\]

Consequently

\[
 3^{n_en_f}\mathcal R_{ef}(s)
 =\prod_{i\in I_e,j\in I_f}(2^e y_i-2^f y_j+3s).  \tag{7}
\]

This keeps every branch and every diagonal term. The forcing constant
has already canceled before any symmetric product is taken. Thus
retaining branch labels alone does not make these pair resultants
sensitive to exact unit forcing.

Anchors retain the constant:

\[
 \frac{x_i+t}{x_i}
 =\frac{2^{e_i}y_i-c+3t}{2^{e_i}y_i-c}.            \tag{8}
\]

For positive roots and \(c=1\), the anchor at \(t=1\) gives

\[
 B(P)=\frac{2^A}{3^K}
       \prod_i\left(1+\frac{2^{1-e_i}}{y_i}\right),\qquad
 \prod_i\left(1-\frac1{2^{e_i}y_i}\right)=\frac{3^K}{2^A}.
                                                               \tag{9}
\]

The second identity uses \(\prod y_i=\prod x_i\). These retain
the real unit forcing, but are exact product identities, not (1).
No bound for the numerator or denominator of an auxiliary integer
certificate follows from (9).

The original numerators \(\rho_i=\Delta x_i\) retain the full
conductor, with \(P_\rho(T)=\prod_i(T-\rho_i)\). Exactly,

\[
 \operatorname{Disc}(P_\rho)
   =\Delta^{K(K-1)}\operatorname{Disc}(P),\qquad
 \operatorname{Res}(P_\rho(T),P_\rho(T+\Delta))
   =\Delta^{K^2}\operatorname{Res}(P(T),P(T+1)).     \tag{10}
\]

Multiplying the ratio in (10) by \(|\Delta|^K\) gives precisely
\(R(P)\). Normalization has canceled the conductor, rather than
proved its divisibility into a small integer. No torsion component or
factor of the original quotient is substituted here.

## A quadratic arithmetic cost despite the small real ratio

For any \(K\ge2\) distinct odd integer roots, write \(R=N/D\) in
lowest positive terms. The absolute shift resultant is odd, while
every pair difference in the discriminant is even. Therefore

\[
 v_2(N)=v_2(\operatorname{Disc}(P))\ge K(K-1).
\]

Since \(N=DR\), (3) implies

\[
 \log D=\log N-\log R
       >K(K-1)\log2-K/2.                           \tag{11}
\]

In particular \(D>1\): for \(K\ge2\),
\((K-1)\log2>1/2\). The ratio is never an integer in this domain.
This is a theorem about the very integer-root objects of the proposed
argument, not a rational control standing in for an integral cycle.

A stronger version is available without a source theorem. Write
\(x_i=2z_i+1\). The determinant of the integer matrix
\((\binom{z_i}{j})_{i,j=0}^{K-1}\) equals the Vandermonde determinant
divided by \(\prod_{j=0}^{K-1}j!\). Thus

\[
 v_2(N)\ge K(K-1)+2\sum_{j=1}^{K-1}v_2(j!).        \tag{12}
\]

The two-point set \(\{1,1+d\}\), with \(d\) positive even, also
shows an uncontrolled height cost at fixed rank:
\(R=d^2/(d^2-1)\) is already reduced. Its real logarithm tends
to zero while both numerator and denominator grow.

Equations (11)--(12) reject treating the small real determinant as a
small integer certificate. They do not refute (1) if a new argument
can relate the rational ratio to \(g\) without this conversion.
Large denominators that are units modulo \(g\) are still invertible
there; the obstruction just proved is their arithmetic height, not an
asserted loss of every original-gcd valuation.

## Why the branch equations cannot be weakened to congruences

The relaxation consisting of monic integer root polynomials, positive
odd distinct roots, and (6) only modulo the **original** \(g\) cannot
imply (1), or its version with any fixed absolute budget in place of 64.

Use the words of
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725's
proved author-recorded rational family]], retaining their original
\(g\). Choose any residue \(a_0\) modulo \(g\) and recursively put
\(a_{i+1}=2^{-e_i}(3a_i+1)\pmod g\). The return closes because
\(g\mid\Delta\) and \(g\mid\rho\). Represent each \(a_i\) by
its unique odd integer \(b_i\) with \(0<b_i<2g\), and put
\(X_i=2gi+b_i\). These are positive odd distinct integers, and

\[
 2^{e_i}X_{i+1}=3X_i+1\pmod g
\]

also across the closing edge. Their branch polynomials obey (6)
modulo \(g\). Their spacing and positive boundary bounds are
(3)--(4). But \(K=6n(n+1)\), \(A=10n(n+1)\), and
\(\log g>[A-10(2n+1)-1]\log2\). Hence
\(\log g-K\) grows quadratically in \(n\), whereas any fixed
multiple of \(\log(2AK(K+1))\) grows logarithmically. This proves
the asserted failure of the modular relaxation. The lifts are not
asserted to satisfy the exact unit equations.

A stronger single control retains an exact constant forcing around
the entire cycle. At \(n=64\), exact reconstruction gives

\[
 K=24960,\quad A=41600,\quad q_w=\Delta/g>1,
 \quad \gcd(q_w,g)=1,
\]

with 40319 bits in \(g\) and 1282 bits in \(q_w\).
Let \(a\) be the least positive odd integer congruent to
\(q_w^{-1}\pmod g\), set \(c=aq_w\), and let
\(X_i=cx_i\) for the actual rational orbit of this word. These
are positive odd distinct integers satisfying

\[
 2^{e_i}X_{i+1}=3X_i+c,\qquad c>1,\qquad c=1\pmod g.           \tag{13}
\]

They give monic integer branch factors for the exact forcing \(c\),
and the unit-forcing branch factors modulo the unchanged original
\(g\). No factorization or prime projection is used.
The exact checks

\[
 g>2^{40309},\quad 2AK(K+1)<2^{46},\quad
 (40309-64\cdot46)\,56>81K
\]

prove failure of (1) on this relaxation, since
\(\log2>56/81\), obtained from the first two terms of
\(2\operatorname{arctanh}(1/3)\). In fact
\(\log g>K+64\log(2AK(K+1))\), already exceeding the universal
spacing upper bound for its proposed right side.
The recipe (13), its word, and its exact checks are retained in the
local evidence. The original unit-forcing word still has
\(29/10<x_0<3\), so it is not in the integral complement.

## Post-mortem and remaining implication

The proposed smallness is valid in the real metric. Its arithmetic
conversion is missing: pair transport loses the forcing, homogeneous
normalization loses the conductor, and clearing the ratio's reduced
denominator incurs at least the quadratic cost (11). Retaining only
the branch congruences is demonstrably insufficient even with integer
roots, positivity, primitivity of the original word, and the original
modulus. None of these statements disproves (1) with the exact
unit-forcing hypotheses.

The attempted repair by interpolation at the integer roots has its
own [explicit lattice and degree costs](integer_interpolation.md).
It does not convert this ratio into the requested certificate.
Increasing a shift range or auxiliary degree without controlling
those costs is not a repair.

The remaining implication is still a conductor-coupling theorem using
the exact equations (6) with \(c=1\), not merely their residue classes,
and avoiding (11). No such theorem, binomial extractor, or easier
sufficient premise is established here. Reopening this resultant
construction requires an explicit integer certificate with its
original-gcd multiplicity and height proved, or a new inequality
that controls \(g\) directly from the exact branch data.
