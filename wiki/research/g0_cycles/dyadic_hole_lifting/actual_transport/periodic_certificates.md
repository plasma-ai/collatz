---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/periodic_certificates
desc: "Periodic original-pair certificates, exact odd-divisor loss, and binary-padding repairs for actual normalized gaps."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/periodic_certificates

***

These are supporting author proofs for
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals|the full LOW residual analysis]].
They preserve the
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|actual primitive coefficients and signed normalizers]].
They do not classify all residuals or supply every integral full return.

## A common-phase norm lattice

Suppose a literal nonclosing word v of length r and exponent sum F
repeats on a source interval. Its map is
\[
 T_v(x)=Px+A/2^F,\qquad P=3^r/2^F,\qquad
 \kappa=-A/(3^r-2^F).
\]
For labels in one phase,
\(x_{a+mr}=\kappa+P^m(x_a-\kappa)\).
If integer coefficients \(c_m\) sum to zero, their polynomial
\(\sum c_m X^m\) is divisible by \(X-1\) in \(\mathbb Z[X]\).
Consequently
\[
 \sum_m c_m x_{a+mr}=(x_{a+r}-x_a)Q(P),
 \qquad Q\in\mathbb Z[X].
\]
If the form is nonzero, its normalized value is a positive integer
prime to six times \(N(x_{a+r}-x_a)\), because \(Q(P)\in\mathbb Z[1/6]\).
Distinct normalized values in this lattice differ by at least twice
that pair norm. A distinct close gap therefore supplies an original
strict pair.

This includes primitive triangles, ordinary reductions, fallbacks and
bounded members whenever all active labels are in one phase. Inactive
anchors do not change the identity. A zero form is not normalized.
The argument keeps the actual primitive coefficient vector; it does not
require the two compared forms to have equal primitive divisors or units.

## Mixed phases require the reduced fixed-point divisor

More generally, suppose a full normalized gap has the periodic root:
\[
 Z=\Lambda(x_a-\kappa)=\eta(x_{a+r}-x_a).
\]
Put \(q=3^r-2^F\) and \(g=\gcd(q,A)>0\).
Since \(\Lambda,C=-\Lambda\kappa\in\mathbb Z[1/6]\), and q is
prime to six, reduction of \(A/q\) gives
\[
 \Lambda=(q/g)v_0,\quad v_0\in\mathbb Z[1/6],\qquad
 \eta=2^Fv_0/g,\quad N(\eta)\ge1/g. \tag{1}
\]
The bound \(N(\eta)\ge1\) is false.

An exact BOD source with K=306,E=485 begins with four copies of
31111131. Here
\[
 P=6561/4096,\quad A=20195,\quad q=2465,\quad
 g=5,\quad\kappa=-4039/493.
\]
The complete source word is retained in the evidence assets. Its actual
original forms and units are
\[
 T_1=2x_{16}+x_{10}-3x_5,\quad u_1=1/864,\qquad
 T_2=x_{11}-2x_{15}+x_{12},\quad u_2=-1/96.
\]
Their distinct close gap is
\[
 Z=-\frac{13311x_0+109053}{268435456}
   =-\frac{27}{327680}(x_8-x_0),\qquad
 N(-27/327680)=1/5.
\]
Its approximate value is -0.345492727879. Exact enumeration of every
pair on all 306 labels shows that the largest norm of any affine pair
projection scalar is 1/5. The virtual root first becomes nonodd at
label 33, with value \(-5812/493\); the next binary valuation is
negative and subsequent ones strictly decrease. A choice of another
pair cannot restore the claimed unit-scale projection.

This example has no leading-deletion loss in its recorded expansion.
It refutes the general mixed-phase amplitude shortcut, not a severe-loss
lemma or the narrower matched H/H hypotheses.

## Binary padding repairs a stated mixed-phase class

Suppose the virtual periodic source agrees with the actual word from a
through a state L beyond every active gap label m, and both states at L
are odd 2-adic units. Let \(s_{\max}\) be the larger actual binary content.
Agreement of the whole word and final oddness gives
\[
 v_2(x_a-\kappa)\ge S_{a,L}+1,\qquad
 v_2(\Lambda)\ge-S_{a,m}-s_{\max}.
\]
The second bound uses integer coefficients and the actual normalizers
term by term. Thus, with \(b=S_{m,L}-s_{\max}+1\),
\[
 v_2(Z)\ge b,\qquad v_3(Z)\ge0.
\]
The ternary inequality follows from \(DZ\in\mathbb Z\) and D prime
to three. Equation (1) now implies
\[
 N(x_{a+r}-x_a)\le gN(Z)\le g|Z|2^{-b}.
\]
Therefore \(2^b\ge2g\) and \(0<|Z|<2\) force an original strict pair.

For the displayed divisor-five witness, \(m=16,L=32,s_{\max}=5,b=20\);
the actual gap valuations are 21 and 3. The pair norm is approximately
\(3.05\cdot10^{-8}\). On the retained 1177 close periodic comparisons,
the conservative padding inequality holds throughout and its sufficient
threshold pays 508. This is a fixed test domain, not universal coverage.
The separate retained five-recipe test has 56 full affine matches, 12
close gaps with scalar norm below one, and no close gap with leading
loss in its recorded deletion procedure. It establishes no general
absence outside those fixed recipes and sources.

## A repeated word can pay without projecting the gap

If a literal word v repeats m times, compare \(x_a\) and \(x_{a+r}\).
Their first m-1 word copies agree, including the final oddness bit, so
\[
 v_2(x_{a+r}-x_a)\ge(m-1)F+1.
\]
If this pair is nonzero and \(H=\max(h_a,h_{a+r})\), positivity gives
\(|x_{a+r}-x_a|<2^{H+1}\), while its ternary valuation is nonnegative.
Thus \((m-1)F\ge H\) implies \(N(x_{a+r}-x_a)<1\).
The residual gap may have a completely different affine root.
This supplies the separate original certificates for all three
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals|nonprojecting loss witnesses]].

## Controls and exact evidence

For \((qx+c)/2\), the fixed point is \(-c/(q-2)\).
The control variables are x-1 for 3x-1 and x+1/3 for 5x+1;
none of the constants above may be dropped in those comparisons.
A native integer cycle repeated over its full period has zero endpoint
difference and is excluded from the nonzero-pair certificate.
No native control cycle is contradicted.

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|shared evidence]]
rebuilds the complete words, original presentations, actual units, all
pair projections of the divisor-five witness, common-phase lattice
multipliers, and padding cases. Standing is author-recorded only.
