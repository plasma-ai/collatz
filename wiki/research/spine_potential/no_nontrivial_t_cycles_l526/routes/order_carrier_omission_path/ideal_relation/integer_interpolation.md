---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/integer_interpolation
title: "Integer-point interpolation retains lattice and run costs"
desc: |
  The evaluation matrix for translation has determinant one but is not
  integral on distinct odd roots. Integer-valued point separation has
  an explicit degree cost from 2-adic proximity, including common
  exponent prefixes. These facts reject an unqualified interpolation repair.
tags: []
sources: []
created: 2026-10-20T21:18:39Z
updated: 2026-10-20T21:18:39Z
---

# Integer-point interpolation retains lattice and run costs

***

This author-recorded calculation by Plasma AI tests a repair of the
[shifted-resultant attempt](shifted_resultants.md): use the actual integer
orbit points, rather than a generic moment basis, to turn its small rational
determinant into an integer certificate. The repair fails in the precise
forms below. No positive cycle is excluded and no relation modulo its
original gcd is produced.

## Translation in the evaluation lattice

Let \(x_0,\ldots,x_{K-1}\) be distinct odd integers and
\(P(T)=\prod_i(T-x_i)\). Define

\[
 V_{ij}=x_i^j,\qquad C_{ij}=\frac1{x_i+1-x_j},\qquad
 T_{ij}=\frac{P(x_i+1)}{(x_i+1-x_j)P'(x_j)}.
                                                               \tag{1}
\]

All denominators are nonzero. Lagrange interpolation gives, for
\(\deg f<K\),

\[
 f(x_i+1)=\sum_jT_{ij}f(x_j).
\]

If \(U\) is coefficient translation \(f(T)\mapsto f(T+1)\) on
this polynomial space, then \(T=VUV^{-1}\). The matrix \(U\) is
integer triangular with diagonal 1, so \(\det T=1\).
The ordinary Cauchy determinant identity, or taking determinants in
(1) and using \(\det T=1\), gives

\[
 \det C=
 \frac{\operatorname{Disc}(P)}
 {|\operatorname{Res}(P(T),P(T+1))|}=R(P).          \tag{2}
\]

Here the sign is positive because the off-diagonal factors occur in
pairs \(1-(x_i-x_j)^2<0\); the discriminant is positive.
Thus the diagonal factors in (1) cancel precisely the shifted-resultant
ratio. The determinant 1 is not a new small determinant carrying \(g\).

More explicitly, every \(P(x_i+1)\) and \(x_i+1-x_j\) is odd.
Consequently

\[
 v_2(T_{ij})=-v_2(P'(x_j))
            =-\sum_{h\ne j}v_2(x_j-x_h)\le-(K-1). \tag{3}
\]

For \(K\ge2\), none of the entries is 2-integral. Translation
preserves the evaluation lattice \(V\mathbb Z^K\), but not all of
\(\mathbb Z^K\). That lattice has index
\(|\det V|=\prod_{i<j}|x_i-x_j|\). Replacing it by the full
integer value lattice discards precisely a denominator-bearing index.

This is not by itself an obstruction modulo the odd original \(g\):
powers of 2 are units there. It does show why integer orbit entries
do not make the evaluation-coordinate matrix integral, and why its
lattice and clearing costs cannot be omitted from a height argument.

For the two-point set \(\{1,1+d\}\), \(d\) positive even,

\[
 T=\begin{pmatrix}1-1/d&1/d\\-1/d&1+1/d\end{pmatrix},
 \qquad \operatorname{den}(T)=d,\qquad
 R=\frac{d^2}{d^2-1}.                              \tag{4}
\]

Thus even at fixed rank the real ratio approaching 1 does not control
the translation denominator. For the attained negative cycle at
\((K,A)=(7,11)\), the integer roots are
\((-17,-25,-37,-55,-41,-61,-91)\), and the exact denominator of
\(T\) is \(121225724928000\). Its positive boundary hypothesis
fails, so it is a transfer control, not a counterexample on the
positive integral complement.

## The degree cost of integer-valued point separation

Allowing polynomials integer-valued on all integers does not give
low-degree integral projectors for free. Let \(a,b\) be distinct
integers with \(2^r\mid b-a\), \(r\ge1\). If
\(f\in\mathbb Q[T]\) is integer-valued on \(\mathbb Z\) and
\(\deg f<2^r\), then

\[
                         f(a)=f(b)\pmod2.         \tag{5}
\]

To prove this, finite differences give the expansion

\[
 f(T)=\sum_{j=0}^{\deg f}c_j\binom{T-a}{j},\qquad
 c_j=\Delta^jf(a)\in\mathbb Z.
\]

For \(1\le j<2^r\), the identity
\(\binom{b-a}{j}=((b-a)/j)\binom{b-a-1}{j-1}\)
shows that this binomial coefficient is even: the last binomial is
an integer, including for negative arguments, and
\(r-v_2(j)\ge1\). Only the constant term survives modulo 2.
This proves (5).

An integer-valued polynomial taking 0 and 1 at these points must
therefore have degree at least \(2^r\). For \(b=a+2^r\) the bound
is attained by \(\binom{T-a}{2^r}\). The required degree can grow
exponentially in the bit length of a gap, with only two interpolation
points. This is a point-specific assertion, not a denominator estimate
for every selected auxiliary polynomial.

The degree cost has an exact word interpretation. Suppose two distinct
entries of an odd integer cycle have equal exponents for \(\ell\)
successive steps, of total exponent \(S\), and their next exponents
are \(e\ne f\). The equal steps give

\[
 2^S(x_{i+\ell}-x_{j+\ell})=3^\ell(x_i-x_j).
\]

At the first differing step the successor entries are odd, so
\(v_2(x_{i+\ell}-x_{j+\ell})=\min(e,f)\). Hence

\[
 v_2(x_i-x_j)=S+\min(e,f),\qquad
 \deg f_{ij}\ge2^{S+\min(e,f)}                     \tag{6}
\]

for any integer-valued projector with values 0 and 1 at this pair.
Primitivity ensures such a first difference exists within one period;
it does not bound its weighted prefix by a logarithm of \(K\).
Every common prefix, run, and depth entering this construction thus
has an explicit possible degree charge. No uniform polynomial bound
for the required projectors has been proved on the integral complement.

The [constant-forcing control](shifted_resultants.md) at
\((K,A)=(24960,41600)\) realizes this cost. Its entries at indices
6 and 9 have 374 matching exponents, of sum 623, followed by
exponents with minimum 2. Their difference has exact 2-adic valuation
625. An integer-valued projector separating them therefore needs
degree at least \(2^{625}\). The exact evidence checks the word
prefix and the difference independently. This cycle has forcing
\(c>1\), with \(c=1\pmod g\); it is a control for the modular
relaxation, not an example in the unit-forcing integral complement.

## Ordinary binomial coordinates do not avoid this issue

For completeness, a change from all ordinary monomials of degree at
most \(m\) to products of coordinatewise binomial polynomials has
triangular matrix \(U_m\) with diagonal
\(1/\prod_i\alpha_i!\). Its denominators divide \(m!\), and its
inverse is integer by finite differences. For a prime \(p>m\),
\(U_m\) and its inverse are therefore integral at \(p\).

Conjugating the full moment operator by \(U_m\) leaves its
\(p\)-primary elementary divisors unchanged. Likewise, multiplying
the compressed inverse by \(U_m\) cannot change its least
\(p\)-power clearing denominator. The particular integral point
can cancel denominators after evaluation, as it already can in ordinary
coordinates; the basis change does not prove a height saving.
For small primes, factorial divisions must be charged explicitly.
For example, \(0=p\pmod p\) but
\(\binom0p=0\) and \(\binom pp=1\).
Integer-valuedness does not imply congruence preservation modulo the
unchanged conductor.

This leaves selected polynomials or minors outside the asserted
obstruction. Their denominators, degree, and original-gcd divisibility
need their own proofs; they are not supplied by full interpolation.

## Post-mortem and reopening condition

The repair tried to exploit the actual integer point rather than merely
count right-hand coefficient values. Its exact translation matrix has
determinant one, but on a proper value lattice. Passing to arbitrary
integer values discards the index \(|\det V|\), while universally integer-valued
projectors can incur the exponential degree in (6). Neither supplies
an integer certificate with the shifted ratio's real height.

This rejects the unqualified interpolation repair, not every auxiliary
polynomial method. A credible successor must construct the selected
polynomials it uses, with their degree and clearing costs bounded on
the actual word domain, and show how they provide a relation or an
upper bound modulo the original \(g\). No such construction is
established here. The exact unit-forcing conductor link remains open.
