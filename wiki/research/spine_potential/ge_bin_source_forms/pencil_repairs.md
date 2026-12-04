---
name: research/spine_potential/ge_bin_source_forms/pencil_repairs
title: "Pencil coherence, lift cost and tested repairs"
desc: "Exact failures of automatic formal-core descent and unpaid quotient operations, together with the thin-image bound and polynomial-clearing obstruction."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# Pencil coherence, lift cost and tested repairs

***

The [[theory/spine_potential/L10506_ge_source_pencil/_index|pencil identity]]
separates the ordinary source from the literal digit prefix:
$q^dY_0=Ny_0+RS$. For $N\ne0$, a zero form has the virtual source
$\widehat y=-RS/N$. Cheapness forces equality with the actual source;
it does not force a common formal rational core.

## Automatic core descent fails locally

[[theory/spine_potential/L10510_ge_cheap_core_coherence/_index|The exact coherence counterexample]]
uses the 18-digit positive source
$y_0=44845516219039159071969236150648831$ at $d=13,s=5$.
A zero form $P$ and $P+(128X-243)X^4$ both have image
$(115,-y_0)$ and complete normalized price below one. Their
Wronskian is nonzero with a simple root at $128/243$, and each
formal numerator-denominator pair is coprime. Their first new
formal coefficients are nonbinary. Equal rational values at one
point neither identify formal series nor complete their digits.

Dividing the base difference by $128X-243$ produces the nonzero
positive form $X^4$, but its complete source price is unpaid.
The [[theory/spine_potential/L10507_ge_short_nonroot_forms/_index|licensed coefficient-envelope descent]]
has a different premise: the full envelope must pay, not only an
evaluation made small by an exact rational root.

On the same literal 18-digit source, retained zero-state forms at
$(d,s)=(16,2),(15,3),\ldots,(10,8)$ are all nonbase and cheap,
with increasing primitive heights. Their rational completions
first leave the binary alphabet at coefficient 18. This is a finite
counterexample to treating degree reduction as automatic height
reduction; it is not an infinite family with one surviving source.

For any binary prefix the nonnegative weights in $S=\sum c_i a_i$
satisfy $0\le a_i\le(p^d-q^d)/R$. Consequently

$$
R|S|\le(p^d-q^d)E(P).
$$

On a nonbase zero form in the positive coset, $R\mid N$, so
$E(P)\ge |N|y_0/(p^d-q^d)\ge Ry_0/(p^d-q^d)$.
Decreasing degree raises this lower bound. Along $d+s=L$ the
normalized homogeneous price $C|N|/q^L$ does not improve at all.
A separate safe coefficient estimate is
$|S|<(p/R^2)p^dH(P)$; replacing $p/R^2$ by the rounded-down
decimal $0.01837$ is false. The retained all-one word with twenty
coefficients $-1$ followed by twenty $+1$ verifies that failure exactly.

## Image rank, rational cores and primitive lifts

A bounded collection of cheap lattice points is not itself a lattice.
At an arbitrary finite window its image can be zero. The retained
99-digit positive source satisfies $Ry_0>q^{3s}$ for every
$16\le s\le32$, obstructing a cheap nonbase zero form in those
windows. On a single hypothetical infinite source, the stronger
short-form theorem supplies a nonzero cheap image eventually;
these are different quantifiers.

Periodicity alone does not force rank one on a short window:
for $010$, $d=2,s=1$, the fitted forms $1,X^2$ have determinant
$q^3$. When the fit includes a whole period, residual vanishing
does extend periodically. A shifted period form can have height one
while its normalized evaluation is $1-\sigma^k$, far from zero;
cheapness is not the additional small-evaluation alignment hypothesis.
The constant and period-13 rational controls have genuine binary
completions, unlike the positive affine fixture.

If one fixed rational core agrees with unbounded prefix lengths,
then the binary series is rational and eventually periodic. The
same follows from a family with bounded degree and bounded primitive
coefficient height, by taking a repeated member. A bounded virtual
source height supplies neither bound, and the short-form theorem
has unbounded degrees. This rigidity input remains open.

There is also no bound on an arbitrary primitive lift from its image.
At the 18-digit fixture, let $H=(128X-243)X^4$ and
$Q_t=X^4+tH$ with $128\mid t$. Its nonzero coefficients
$1-243t,128t$ have gcd one, its image is independent of $t$,
and its height is unbounded. Subtracting $tH$ recovers a minimum
in this explicit family; a general bound for the minimum lift in a
base-lattice coset is not supplied. The tested rational-slope repair
between $P$ and $P+X^4$ returns $X^4$ exactly, still unpaid on the
same source.

## A thin wrong-sign image bound

[[theory/spine_potential/L10511_ge_thin_wrong_sign_images/_index|The zero-completed negative source]]
gives a useful exact concentration statement. Put
$\xi=(R/p)\sum_{j<d+s}\epsilon_j\sigma^j>0$.
For a fitted form with $N>0,S<0$,

$$
\xi N+R|S|\le q^d\sigma^sE(P).
$$

Thus two such images are collinear whenever
$E(P_1)E(P_2)<R\xi p^{2s}/q^{d+s}$. At $d=2s$ this threshold
decays. At $d=\lceil6s/5\rceil$, a coefficient-box argument gives
a nonzero fitted form with

$$
H(P)\le(2(d+1))^{\lceil s/(d+1-s)\rceil}\le(2(d+1))^5.
$$

Indeed, with $m=d+1$, $k=m-s$ and $h=(2m)^{\lceil s/k\rceil}$,
$h^k\ge(2m)^s$, while $(h+1)^m>h^m$ and $(mh+1)^s\le(2mh)^s$.
This gives strictly more coefficient-box points than residual images.
The collinearity threshold now grows at exponential rate
$p^2/q^{11/5}>1$. Using $\xi\ge R/p$ when the first digit is one,
the exact bound forces collinearity for all wrong-sign forms under
this height estimate at $s=256,512,1024$. Those are inequality tests,
not assertions that such pairs or positive infinite sources exist.

The missing step is independent short images. Full image rank two
of the unrestricted kernel does not provide them. The retained
independent wrong-sign affine pair lies above the bound, as required.
Thinner degree changes the price balance but does not close the gap.

## The polynomial-clearing repair is blocked

[[theory/spine_potential/L10512_binary_polynomial_clearing_obstruction/_index|Reduction modulo a prime]]
proves that no nonzero polynomial over a finite extension of
$\mathbb Q_\ell$ can make the coefficients of an aperiodic binary
series tend to zero. The recurrence identity
$(128-243z)Y=128y_0+115zF$ gives the same obstruction for the
state series, including primes 5 and 23. This settles the stated
polynomial-multiplier first test negatively. No analytic continuation
or external meromorphic rationality theorem is imported.

These failures target the precise attempted implications. They do
not refute GE_bin, quantitative rigidity with additional hypotheses,
or the [[research/spine_potential/ge_bin_source_forms/short_forms|joint sign/content supplier]].
The latter has exact complementary first tests and is the live next
attempt. A larger survivor census would not replace its missing
integer height estimate.
