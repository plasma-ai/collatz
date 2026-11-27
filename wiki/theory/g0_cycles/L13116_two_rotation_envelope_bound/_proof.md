---
name: theory/g0_cycles/L13116_two_rotation_envelope_bound/_proof
desc: "Ordinary crossing gaps force three consecutive dyadic charge levels and collapse the signed envelope span."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T07:50:00Z
---

# theory/g0_cycles/L13116_two_rotation_envelope_bound/_proof

***

All indices are cyclic. A dyadic power means $2^j$ with $j\in\mathbb Z$.
The profile relation in the statement gives $MA=2^a$ and $MB=2^b$.
The cyclic determinant $D=2^{\sum e_i}-3^K$ is positive by multiplication
of the source rows, so $M$ is invertible.

## A minimum cone

For a positive native source $X$, forcing $c>0$, multiplier $g>0$ and
minimum $m$, define $M_gZ=2^e Z_{\mathrm{next}}-gZ$ and

$$\mathcal C_m=\{Z>0:0<M_gZ,\quad mM_gZ\le cZ\}.$$

Equivalently its row inequalities are

$$gZ_i<2^{e_i}Z_{i+1}\le(g+c/m)Z_i.$$

The cone is closed under positive scaling and nonzero nonnegative linear
combinations. It is also closed under coordinatewise minimum and maximum.
For the minimum's upper bound choose its input at $i$, and for its lower
bound choose its input at $i+1$. For the maximum use the opposite choices.
The displayed inequalities then give the asserted bounds, including the
strict lower bound.

Each rotation profile belongs to this cone, since its charge divided by
its value is $c$ divided by a rotated source state. Thus both envelopes
belong to it. Whenever a positive scalar multiple of either envelope has
charges $c2^h$, its literal target $Z/2^h$ has every state at least $m$.
This also excludes every positive lattice expression in source rotations
as a strict-minimum constructor.

## Three consecutive levels

If positive dyadic powers $P,Q,R$ satisfy $2P+R=3Q$, then either
$P=Q=R$ or $(P,Q,R)=(t,2t,4t)$ for a dyadic power $t$.
Indeed write $P=2^p$, $R=2^r$. If $r\le p$, valuation gives
$Q=2^r$ and then $2^{p+1}=2^{r+1}$, so $p=r$. If $r=p+1$,
the left side is a power of two and cannot be three times a power of two.
If $r\ge p+2$, valuation gives $Q=2^{p+1}$, and the identity gives
$R=2^{p+2}$.

Consequently, if $\alpha2^d+\beta$ is a positive dyadic power at
three consecutive integer values of $d$, then $\alpha=0$ or $\beta=0$.
The three values satisfy $2P+R=3Q$; the constant case forces $\alpha=0$,
and the geometric case forces $\beta=0$.

## The original two-profile span

More generally suppose $A,B$ have binary literal exponent words $f^A,f^B$.
Put $\delta_i=a_i-b_i$. Then

$$\delta_{i+1}-\delta_i=f^A_i-f^B_i\in\{-1,0,1\}.$$

Consider $Z=\alpha A+\beta B$ with positive power charges and legal
output exponents. Its charge divided by $2^{b_i}$ is
$\alpha2^{\delta_i}+\beta$.
If $\delta$ takes at least three distinct values, its unit-step cyclic
walk visits three consecutive levels. The preceding lemma forces one
coefficient to vanish; invertibility of $M$ leaves a dyadic rescaling of
one original profile and hence its original literal target.

If $\delta$ is constant, the profiles are proportional by invertibility
and the same conclusion follows. The remaining case has two adjacent
levels $d,d+1$. The output height minus $b_i$ has two integer values,
whose difference we call $\kappa$. At an upward transition of $\delta$,
$f^B_i=1$, so output legality gives $1+\kappa\ge1$. At a downward
transition, $f^B_i=2$, so $2-\kappa\ge1$. Both transitions occur
in a nonconstant cyclic walk. Therefore $\kappa\in\{0,1\}$.
For $\kappa=0$ the charges are a common dyadic multiple of $MB$;
for $\kappa=1$ they are such a multiple of $MA$. Invertibility again
identifies the same literal target. No integrality was needed in this part.

## Ordinary crossings

Return to the ordinary source in the statement. If the two rotations
are the same, their profiles are proportional, and the original-span
argument applies. Otherwise primitivity makes their aligned odd integer
states distinct. Indeed repeated states in one deterministic odd orbit
would give a shorter period. Their dyadically shifted potentials cannot
tie: equality would identify two distinct odd integers after a power-of-two
scaling.

Set $\Delta_i=A_i-B_i$. Its row equation is

$$2^{e_i}\Delta_{i+1}=3\Delta_i+2^{a_i}-2^{b_i}.$$

If $\Delta_i>0$ and $\Delta_{i+1}<0$, then $\delta_i<0$.
For $d=-\delta_i>0$, write

$$\Delta_i=2^{a_i}(x_{i+r}-2^d x_{i+s})=2^{a_i}n.$$

Here $n$ is a positive odd integer. Strict reversal requires
$3n<2^d-1$, hence $d\ge3$. By interchanging the two profiles,
a negative-to-positive crossing requires $\delta_i\ge3$.
These bounds use actual odd integers and forcing one. For native forcing
$c$, the first bound would instead be $3n<c(2^d-1)$.

If no crossing occurs, the envelopes are the original profiles in a fixed
order, already handled. Otherwise follow a maximal positive-$\Delta$
interval. Immediately after its initial crossing, $\delta\ge2$, since
the crossing row had $\delta\ge3$ and each step changes it by at most
one. At its terminal positive phase, $\delta\le-3$.
The interval therefore visits $1,0,-1$. At each of these levels the next
$\Delta$ is still positive: a positive-to-negative crossing requires
$\delta\le-3$, and equality of potentials is impossible.

On each of these three rows the upper envelope is $A$ at both endpoints
and the lower is $B$. Thus, for $Z=\alpha U+\beta V$,

$$\frac{(MZ)_i}{2^{b_i}}=\alpha2^{\delta_i}+\beta$$

is a dyadic power at $\delta_i=1,0,-1$. The three-level lemma forces
one coefficient to vanish. Positivity of $Z$ makes the surviving scalar
positive. The minimum cone then gives $Z_i/2^{h_i}\ge m$ everywhere,
as required.

## Exact scope

All real coefficients and all integer additive height constants were
allowed. The result excludes this constructor even if a target happens
to satisfy additional integrality conditions; it does not exclude the
hypothetical binary source itself. A source of native forcing greater
than one need not obey the crossing bound. The multiplier-five cycles
are also outside that bound, whose coefficient is specifically three.
Positive signed cycles and negative ordinary cycles fail the positive
unit-forcing source assumptions. Finite tests of these controls and
consecutive-triple repairs do not extend the theorem to other constructors.
