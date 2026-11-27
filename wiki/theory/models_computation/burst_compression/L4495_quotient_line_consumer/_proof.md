---
name: theory/models_computation/burst_compression/L4495_quotient_line_consumer/_proof
title: "Conditional exclusion by the short quotient line: proof"
desc: "Exact arguments with the original prefix costs and all integrality conditions retained."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Conditional exclusion by the short quotient line: proof

***

Use [[theory/models_computation/burst_compression/L4494_source_quotient_area/_index|L4494's necessary source lattice and quotient metric]].
Take any exact Gauss-reduced basis $e,f$ of its rank-two image lattice;
write the Gram matrix as $\left(\begin{smallmatrix}a&b\ b&c\end{smallmatrix}\right)$
with $a>0$, $a\le c$, $2|b|\le a$. Let $B_n=(2n+1)R_n^2$.
An exact unimodular transformation and these rational inequalities
certify that the first minimum is $a$: the form is at least
$a(x^2-|xy|+y^2)\ge a$ on nonzero integral pairs.

If $a>B_n$, no paid nonzero source image exists. Otherwise L4494 gives
$ac-b^2>B_n^2$, so
$c-b^2/a>B_n$. Every lattice vector outside the line of $e$ has a
nonzero integral $f$ coefficient, and hence squared norm at least
$c-b^2/a>B_n$. All paid candidates therefore lie on the first line.
In normalized coordinates its actual slope is
$g_Ae_1/(g_Be_2)$, not $e_1/e_2$; $e_2=0$ gives the vertical line.

[[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493 supplies a paid nonzero pair]]
for every $n\ge2$. If one fixed ordinary source $w\ge129$ existed,
all such pairs would be on $A=wB$ for every sufficiently large $n$.
Cofinal absence of a short line, or cofinal rejection of its slope
as an integer at least 129, contradicts this. The weaker hypothesis
that each fixed $w\ge129$ fails to equal the short-line slope at
arbitrarily large orders is also sufficient. A varying integer slope
need not be excluded uniformly for that weaker consumer.

In the original guarded positive-ramp setting $w=1+b_0$, with
$b_0>0$ and $v_2(b_0)\ge7$, so $w\ge129$. Neither the quotient
area nor the Gauss computation supplies cofinal rejection.

## Exact minimum for three-integral ratios

There is also an exact refinement of the finite test. Write the normalized
full image HNF as $((1,h),(0,c))$, with $\gcd(h,c)=1$; both coordinate
images are primitive. Put $T=\beta-\alpha>0$ and $\ell=v_3(c)$.
A pair with three-integral actual ratio has first normalized coordinate
divisible by $3^{T+\ell}$. If its valuation were below $\ell$, the
second coordinate would have the same valuation, contradicting $T>0$;
otherwise the second has valuation at least $\ell$ and proves the claim.

The necessary refined lattice has basis
$((3^{T+\ell},3^{T+\ell}h),(0,c))$. Write its coordinates as
$(3^{T+\ell}X,3^\ell Y)$. The resulting lattice has basis
$((1,3^Th),(0,c/3^\ell))$ and determinant prime to three, so it is
saturated at three. The exact ratio condition becomes $v_3(X)\ge v_3(Y)$,
with $Y\ne0$. A minimum can have all common powers of three divided out,
so it has unit $Y$.

Transport the metric and Gauss-reduce this refined lattice. If the first
basis vector has unit $Y$, it realizes the minimum. Otherwise the second
does, since the lattice is saturated at three. A vector parallel to the
first is ineligible after primitive division. Among vectors with second
coefficient $\pm1$, Gauss reduction makes the second basis vector shortest.
For absolute second coefficient at least two the squared norm is at least
$4(c-b^2/a)\ge3c$. Thus in the second case the exact eligible minimum is
$c$. This proves the finite algorithm; it gives no uniform lower bound.

The actual source constraint uses ordinary integrality at three and at
the archimedean place, together with the same original two-adic identity.
It is not a consequence of rationality in $\mathbb Q_2$ alone. The
literal signed and multiplier-five cycles remain outside the positive
ramp consumer for the reasons stated in L4493.
