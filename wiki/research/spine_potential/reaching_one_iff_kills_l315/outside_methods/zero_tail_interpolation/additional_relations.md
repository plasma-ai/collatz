---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/additional_relations
desc: |
  Tests of two proposed independent relations: iterated integral
  division and identifying real and binary sums. Exact natural and
  relaxed coefficient controls show what the positive integral
  quotient does not supply. No whole-H1 exclusion follows.
tags: []
sources: []
created: 2026-10-21T02:22:28Z
updated: 2026-10-21T02:22:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/additional_relations

***

These author-recorded tests by Plasma AI ask whether the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|positive integral quotient]]
supplies an independent relation for the whole-H1 interpolation
argument. The first attempt would propagate division by \(2-3X\)
and use the resulting additional value in a mixed auxiliary. The
second would compare the real and binary values of the same formal
series. Both automatic implications fail at the scopes stated here.
The special coefficients of an actual zero series and the whole H1
condition cannot be omitted from a replacement.

## A second integral carrier is additional information

The natural condition gives
\[
F(2/3)=-(n+1)\quad\text{in }\mathbb Q_2,
\qquad G=\frac{F+n+1}{2-3X}\in\mathbb Z[\![X]\!].
\]
To repeat the operation with an ordinary integer carrier \(b\), one
would need
\[
\frac{G+b}{2-3X}\in\mathbb Z[\![X]\!],
\quad\text{equivalently}\quad G(2/3)=-b.
\tag{1}
\]
The equivalence is the same coefficient-divisibility argument used for
the first quotient. Positivity of its coefficients does not give (1).

The actual natural seed 3 has the complete trajectory
\(3,5,8,4,2,1,2,1,\ldots\). Its zero series and quotient are
\[
F=X^2+3X^3+9X^4+\frac{27X^6}{1-3X^2}
 =\frac{X^2+3X^3+6X^4-9X^5}{1-3X^2},
\]
\[
G=\frac{F+4}{2-3X}
 =\frac{2+3X-X^2+3X^4}{1-3X^2},
\qquad G(2/3)=-\frac{112}{9}.
\tag{2}
\]
All the coefficients of \(G\) are positive integers, starting
\(2,3,5,9,18,27,54\). There is no integer \(b\) in (1).
Odd clearing repairs this particular example:
\((9G+112)/(2-3X)\) has integer coefficients. It costs the new
factor nine and uses the additional rational value in (2).

Even allowing arbitrary odd clearing does not follow from the
positive integral quotient condition alone. Here is a control which
deliberately relaxes the special zero-series coefficients. Put
\[
H(X)=\sum_{m\geq1}X^{m!},\qquad
G(X)=\frac1{1-3X}+H(X),\qquad
F(X)=(2-3X)G(X)-2.
\tag{3}
\]
If \(\delta_k\) indicates the positive factorial exponents, then
\(g_k=3^k+\delta_k>0\), \(c_0=0\), and
\[
c_k=3^k+2\delta_k-3\delta_{k-1}\geq0
\qquad(k\geq1).
\]
Thus \(F\) has nonnegative integer coefficients, \(G\) has positive
integer coefficients, and \(F(2/3)=-2\) in \(\mathbb Q_2\).
But
\[
G(2/3)=-1+\sum_{m\geq1}(2/3)^{m!}
\tag{4}
\]
is irrational, so no nonzero integer multiple of it is an integer.

Here is an elementary proof of the irrationality used in this control.
Write \(S_M=\sum_{m=1}^M(2/3)^{m!}\). If its binary limit were
\(a/b\), choose \(b>0\) odd in lowest terms. The nonzero binary
tail has valuation exactly \((M+1)!\). Consequently the integer
\[
N_M=3^{M!}(a-bS_M)
\]
is nonzero and divisible by \(2^{(M+1)!}\). On the other hand
\(0<S_M<2\) in the real embedding, so
\[
2^{(M+1)!}\leq |N_M|
 \leq (|a|+2b)3^{M!},
\]
which fails as \(M\to\infty\). This proof concerns the explicit
factorial-gap control, not arbitrary H1 gaps.

**Post-mortem.** Repeated division would give independent value
information only if the next specialized quotient value were known
rational with a controlled denominator. The actual seed 3 defeats
automatic integer propagation. The relaxed model (3) defeats even
automatic rational propagation from positivity and first-quotient
integrality. Its first nonzero coefficient is 5, so it is not an actual
zero series, whose first nonzero coefficient must be 1. No H1 or
Collatz counterexample is claimed. A retry must prove a new relation
using the special coefficient arithmetic and H1; clearing denominators
alone supplies no such relation.

## Convergence at two places does not identify their values

A second proposed escape is to use a positive real sum to contradict
the negative integer binary value. This is not a valid comparison
without an additional identity between the two values, even when the
first quotient is positive and integral.

For a precise relaxed control, define
\[
g_0=1,\quad c_0=0,\qquad
c_k=g_{k-1}\bmod2,\quad
g_k=\frac{3g_{k-1}+c_k}{2}\quad(k\geq1).
\tag{5}
\]
All \(g_k\) are positive integers and every \(c_k\) is 0 or 1.
With \(G=\sum g_kX^k\) and \(F=\sum c_kX^k\), the exact
formal identity is
\[
(2-3X)G=F+2.
\tag{6}
\]
In the binary field \(G(2/3)\) converges because its coefficients
are integers. Equation (6) gives \(F(2/3)=-2\). In the real field
the bounded coefficients make \(F(2/3)\) converge absolutely, and
\(c_1=1\) gives
\[
\frac23\leq F(2/3)_{\mathbb R}\leq2.
\tag{7}
\]
Thus the real and binary values differ. There is no contradiction:
\(G(2/3)\) does not converge in the real field, since
\(g_k\geq(3/2)^k\), so (6) cannot be evaluated there by multiplying
two convergent series.

The first coefficients of \(F\) are
\((0,1,0,1,1,0,0,0,1,1,0,1,0,0,1,1)\).
This is not the required zero series: successive nonzero coefficients
stay 1 instead of being successive powers of three. Its role is to
test the inference from simultaneous convergence and an integral
quotient, not the actual H1 hypothesis.

**Post-mortem.** A real irrationality theorem would concern the real
value; binary rationality concerns a different value unless an
additional arithmetic identity connects them. A real tail estimate
alone cannot bridge that gap. The direct control (5)--(7) settles the
automatic-value-identification attempt without importing a source
theorem. The original special-coefficient, whole-H1 norm problem
remains open, as does any genuinely new relation connecting its two
places.
