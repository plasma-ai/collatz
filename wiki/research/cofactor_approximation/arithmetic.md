---
name: research/cofactor_approximation/arithmetic
title: "Arithmetic constructions and their exact limits"
desc: "Reserved-digit rejection, a signed approximation criterion and two failed nested-log height constructions."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T14:01:31Z
---

# Arithmetic constructions and their exact limits

## The exact arithmetic target

Let \(L=\log(9)/8\), \(\lambda=4L\) and \(3^{\eta+3}L=-1\), with the even
exponent convention. The recurrence and unique compatible residue lifting are
proved in [[theory/models_computation/L9233_exact_cofactor_centers/_index|the exact-center claim]].
The desired eventual bound is

\[
v_2(h-\eta)<h,\qquad h>0\text{ even}.
\]

Equivalently, \(v_2(3^{h+3}L+1)<h+2\). The corrected finite cofactor
shows that this is also equivalent to \(s(h,1)<h\), even when the two leading
valuations tie. A purely integer version is

\[
V_h=3^{2^{h+1}+h+3}-(3^{h+3}-2^{h+3}),\qquad
s(h,1)\ge h\iff v_2(V_h)\ge2h+5.
\]

Indeed \(V_h=2^{h+3}(3^{h+3}A_h+1)\). An estimate at the scale of a product
of the logarithmic height of \(3^{h+3}-2^{h+3}\) and the logarithm of the
large exponent has quadratic scale in \(h\); the needed cutoff is \(2h+4\).
No such bound is imported here. Real estimates do not bound this 2-adic
valuation, and an algebraic-argument logarithm theorem cannot silently take
\(L\) as an algebraic input.

## Finite rational reconstruction

The retained driver computes \(L\) modulo \(2^{1024}\) from the exact
recurrence and lifts \(\eta\) to 600 bits, verifying the root congruence by
modular exponentiation. At training precisions \(32,64,128,256,512\), an
extended-Euclidean rational candidate is reconstructed using only the training
residue. Every candidate fails on 64 reserved later bits. This is rejection
of those five candidates, not proof of irrationality or of an approximation
measure. No conclusion here uses a cached large digit census.

The [[theory/models_computation/L9236_dyadic_logarithm_pade_bound/_index|one-log Padé argument]]
proves \(L\) irrational. If \(\eta\) were an ordinary integer, its defining
equation would make \(L\) rational, so that case is excluded. A rational
noninteger \(\eta=a/b\) would make \(L\) algebraic; irrationality of \(L\)
does not exclude that possibility. No transcendence theorem is installed as
a premise, and the rationality of \(\eta\) remains unresolved here.

## A sufficient signed-height criterion

Suppose \(a\le0\), \(b>0\) is odd, \(H=\max(|a|,b)\), and
\(K=v_2(b\eta-a)\). If an ordinary positive integer \(h\) satisfies

\[
K\le h,\qquad (h+1)H<2^K,
\]

then \(v_2(h-\eta)<K\le h\). Otherwise the positive integer \(bh-a\)
would be divisible by \(2^K\), while it is at most \((h+1)H<2^K\).
Thus a family of signed approximants whose intervals
\([K,2^K/H-1)\) cover all sufficiently large positive integers would prove
the desired bound. This is a proved conditional criterion, not an existence
assertion for the required family.

## Direct and symmetry-reduced first constructions

As a formal power series with removable singularities at zero, set

\[
F(x)=-3-\frac{2\log(\log(1+x)/x)}{\log(1+x)},\qquad \eta=F(8).
\]

Exact diagonal Padé approximants give the following reduced height bit lengths
and exact 2-adic error valuations. The numerator is negative and denominator
positive odd in every displayed case.

| Order | Height bit length | \(v_2(b\eta-a)\) |
| --- | --- | --- |
| 4 | 30 | 17 |
| 8 | 101 | 30 |
| 12 | 246 | 43 |
| 16 | 454 | 61 |
| 24 | 1062 | 90 |

The identity \(F(-x/(1+x))=-F(x)-4\) suggests removing the involution before
forming approximants. Put \(t=x/(x+2)\), \(z=t^2\), and
\(A(z)=\operatorname{atanh}(\sqrt z)/\sqrt z\), interpreted by its rational
power series. Since \(\log(1+x)=2tA(z)\) and
\(\log(1-t)=\tfrac12\log(1-z)-\operatorname{atanh}(t)\), direct substitution
gives

\[
F(x)+2=tG(z),\qquad
G(z)=-\frac{\tfrac12\log(1-z)+\log A(z)}{zA(z)},\qquad
\eta=-2+\frac45G(16/25).
\]

This distinct construction also fails the needed height balance:

| Order | Height bit length | \(v_2(b\eta-a)\) |
| --- | --- | --- |
| 1 | 21 | 11 |
| 4 | 136 | 34 |
| 8 | 512 | 66 |
| 16 | 2155 | 132 |
| 24 | 5126 | 193 |

All rows are recomputed using exact rational linear algebra and the separately
lifted center. Height bit length \(B\) means \(2^{B-1}\le H<2^B\); each
displayed error precision is below \(B\), so its sufficient interval is empty.
These failures concern the displayed constructions and orders, not all Padé
or simultaneous approximation methods. A different family needs a proof of
its all-orders signed height gain before it can close the arithmetic link.

The one-log construction has a better height balance and proves irrationality,
but substituting the special approximant \(-8/3^{h+3}\) introduces the real
factor \(3^{h+3}\) into its integer cross-product. The retained bound does not
overcome that factor at the required precision. Ordinary irrationality and the
needed restricted-denominator estimate are different conclusions.

The [[research/cofactor_approximation/separation_and_comparison/_index|separation
and comparison analysis]] gives a countermodel to the proposed equivalence
between eventual separation and a finite integer approximation exponent.
It also retains the distinct two-stage logarithm repair and its sixteen
exact failed height tests. Neither arithmetic failure excludes all
approximation methods.
