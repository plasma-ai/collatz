---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/positive_schur
desc: |
  Positive Schur transforms of the literal decoder give nonzero rational
  approximants with binary contact. Their primitive numerator height is
  unpaid; an explicit infinite changed-carrier model prevents a height
  theorem from the analytic and valuation conditions alone.
tags: []
sources: []
created: 2026-10-21T22:20:00Z
updated: 2026-10-21T22:20:00Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/positive_schur

***

The attempted supplier for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/_index|positive-natural H1 exclusion sketch]]
is a positive rational approximation to zero in \(\mathbb Q_2\), with
primitive numerator smaller than its forced power of two. The decisive
test is its integer height after all cancellations. The Schur operation
below proves positivity and contact, but not that height. This is an
author-recorded source test by Plasma AI, not a new exclusion theorem.

## An operation in both completions

Use the fixed original \(a=n+1\), series \(Z\), and positive real
number \(L=a+Z_{\mathbb R}(2)\) from the linked account. Choose an
odd positive integer \(M>L\), fixed throughout the construction, and put
\[
g_0(z)=\frac{a+Z(2z)}M,
\qquad \gamma_j=g_j(0),\qquad
g_{j+1}(z)=\frac{g_j(z)-\gamma_j}
                 {z(1-\gamma_j g_j(z))}.
\tag{1}
\]
Every coefficient of \(g_0\) is nonnegative and its real sum is
\(g_0(1)=L/M<1\). This places it in the Schur class: on the unit
disc its absolute value is at most that real sum. The standard
operation and its inverse are given in Barry Simon,
[*Orthogonal Polynomials on the Unit Circle*, section 1.3](https://math.caltech.edu/opuc/OPUC_Sec1-3.pdf),
printed page 30, equations (1.3.34)--(1.3.38). Only that operation is
used; the needed positivity and arithmetic properties are proved here.
An analytic approximation theorem in that source is not an integer
height theorem.

Inductively all coefficients in (1) are nonnegative and
\[
0\leq\gamma_j\leq v_j:=g_j(1)<1,
\qquad
v_{j+1}=\frac{v_j-\gamma_j}{1-\gamma_j v_j}\leq v_j.
\tag{2}
\]
Indeed the numerator after division by \(z\) has nonnegative
coefficients. Write the remaining denominator as
\((1-\gamma_j^2)-\gamma_j(g_j-\gamma_j)\); its reciprocal has
nonnegative coefficients and converges at one because
\(\gamma_jv_j<1\). This proves (2), including convergence of the
whole transformed coefficient sum. Constant iterates simply give
zero for the subsequent iterate.

The arithmetic normalization is equally explicit. The constant
\((a+z_0)/M\) is even in \(\mathbb Z_2\): it is \((n+1)/M\) for
odd \(n\), and \((n+2)/M\) for even \(n\). For every \(k\geq1\),
\([z^k]g_0\) has binary valuation at least \(k\). It follows that
all coefficient denominators remain odd and, for \(j\geq1\),
\[
v_2([z^k]g_j)\geq j+k\quad(k\geq0),
\qquad v_2(\gamma_0)\geq1.
\tag{3}
\]
Zero coefficients have infinite valuation. For the induction, the
constant of \(1-\gamma_jg_j\) is the odd unit
\(1-\gamma_j^2\). Its coefficient of positive degree \(k\) has
valuation at least \(2j+k\) for \(j\geq1\). Its inverse has the
same lower bound in positive degrees. Multiplying by
\((g_j-\gamma_j)/z\) gives (3) with \(j+1\). For \(j=0\), the
even constant and the bounds \(v_2([z^k]g_0)\geq k\) give the
first induction step directly.

Thus every \(g_j(1)\) converges also in \(\mathbb Q_2\). In that
completion \(g_0(1)=0\) by the natural decoder, whereas its real
value in (2) is positive. These are distinct sums of the same rational
coefficients.

## Nonvanishing is supplied; primitive height is not

Let \(r_R\) be the rational number obtained by setting the \(R\)-th
iterate to zero and applying the first \(R\) inverse transformations
at \(z=1\). Explicitly, for \(R\geq1\),
\[
S_\gamma(t)=\frac{\gamma+t}{1+\gamma t},\qquad
r_R=S_{\gamma_0}\circ\cdots\circ S_{\gamma_{R-1}}(0).
\tag{4}
\]
All parameters are nonnegative and less than one, with
\(\gamma_0>0\), so \(0<r_R<1\). Each parameter is also even in
\(\mathbb Z_2\). For even binary arguments,
\[
S_\gamma(u)-S_\gamma(v)
 =\frac{(1-\gamma^2)(u-v)}{(1+\gamma u)(1+\gamma v)}
\tag{5}
\]
preserves binary valuation. Since \(v_2(g_R(1))\geq R\), replacing
it by zero in the inverse composition gives
\(v_2(r_R-g_0(1))\geq R\).
Write \(r_R=N_R/D_R\) in lowest terms with positive denominator.
The denominator is odd, and natural realizability therefore forces
\[
\boxed{2^R\mid N_R,\qquad 0<2^R\leq N_R<D_R.}
\tag{6}
\]
A bound \(N_R<2^R\) at any order would contradict (6).
It is the missing supplier, not a consequence of (2).

At \(z=1\) the inverse matrices commute. This makes the unpaid
arithmetic visible:
\[
r_R=\frac{\prod_{j<R}(1+\gamma_j)-\prod_{j<R}(1-\gamma_j)}
          {\prod_{j<R}(1+\gamma_j)+\prod_{j<R}(1-\gamma_j)}.
\tag{7}
\]
The real bound gives
\(\sum_{j<R}\operatorname{arctanh}(\gamma_j)
\leq\operatorname{arctanh}(L/M)\), but does not bound the odd
denominators or the primitive numerator of (7). In fact a nonzero
\(\gamma_j\), \(j\geq1\), already has primitive numerator at
least \(2^j\) and still larger denominator, by (2)--(3).
The real smallness of a parameter is not a small arithmetic height.

Even the literal coefficients do not keep the evident initial prime
set under this operation. For the entire word
\(1^5 0\,1^6 0\,1^7 0\cdots\), use the analytic control
\(a=2,M=3\). Its real sum satisfies
\[
Z_{\mathbb R}(2)\leq\frac{(2/3)^5}{1-3(2/3)^7}<1,
\]
so this normalization is valid. Direct coefficient division gives
\[
\gamma_0=2/3,\qquad \gamma_5=32/405,\qquad
\gamma_{10}=\frac{2048}{3(405^2-32^2)}=\frac{2048}{489003}.
\tag{8}
\]
The intervening parameters are zero. The new odd factor
\(405^2-32^2=163001\) is coprime to 15. A source theorem requiring
denominators supported on the initial primes 3 and 5 cannot be applied
on that basis. This does not prove infinitely many new primes, nor
does the control assert \(Z_{\mathbb Q_2}(2)=-2\).

## An infinite control for the analytic supplier

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/carrier_control|changed-carrier construction]]
starts at \(y_0=32\), uses the same ramp word, and replaces the zero
step by \((y+u_j)/2\), choosing the specified positive odd unit
\(u_j<3\,2^{j+8}\). It has positive integer states for the whole
word, the whole-future H1 property, and series
\[
\widetilde Z(X)=\sum_j u_j3^{-O_{k_j}}X^{k_j},\qquad
k_j=5+7j+j(j-1)/2,
\qquad \widetilde Z_{\mathbb Q_2}(2)=-32.
\tag{9}
\]
Its coefficients have the same binary and ternary valuations as the
literal ramp. They have positive finite real sum, with an even stronger
tail bound than exponential decay in its future pd floor. In particular,
with \(q=2/3\),
\[
32+\widetilde Z_{\mathbb R}(2)
 <32+\frac{768q^5}{1-6q^7}<257.
\tag{10}
\]
Thus \(a=32,M=257\) satisfies every analytic and binary hypothesis
used in (1)--(7), and (6) holds for **every** \(R\) for this explicit
infinite construction. A supplier of \(N_R<2^R\) at some order from
those properties alone is false. This is an infinite obstruction to
that supplier, not a finite search miss. The map in (9) changes the
carrier and is not a Collatz counterexample.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence/_index|exact finite evidence]]
reconstructs this control and checks 24 Schur parameters, coefficient
valuations, full primitive reductions and (7). It also checks (8) for
the literal analytic control. Those finite checks test the operation;
the all-order conclusion rests on the induction above and the linked
infinite construction, not on the checked cutoff.

## Post-mortem and remaining obligation

Schur normalization successfully supplies a positive nonzero rational
value and increasing binary contact, without an angle-selection gap.
It does not supply the required primitive height. Using bounded real
parameters to ignore their denominators fails in (8); deriving that
height from the preserved analytic, support and valuation conditions
fails for every order of (9).

A continuation would have to exploit the exact units
\([X^{k_j}]Z=3^{-O_{k_j}}\) to control the primitive products in (7)
for a hypothetical natural H1 source. No such cancellation law is
proved or presently supplied by the inspected Schur source. Repeating
the same analytic normalization or extending the finite parameter
table cannot fill it. Positive-natural H1 exclusion, and hence the
named G1 consumer, remains open at its original strength.
