---
name: theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_proof
desc: "Exact argument and scope of L11656."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_proof

***

Use the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag construction]] and the [[theory/g0_cycles/L11654_prime_power_lag_admission/_index|prime-power criterion]].

Let h>=3 be odd. Choose B congruent to 3h modulo 4, put E=B-h+1>1, and set

    u=(1^(h-1), E),
    v=(1^(h-1), E+4),
    w=u u u u v,  K=5h,  A=5B+4.

Assume D=2^A-3^K>0. Put a=3^h, b=2^B and c=3^h-2^h. The exact carry is

    C(w)=c(a^4+a^3 b+a^2 b^2+a b^3+b^4).

The distinct highest exponent makes w primitive. At its native forcing
d=D/gcd(D,C(w)), the entire orbit X is a positive odd integer cycle of
actual period K.

**Full source 5-cancellation.** Since 3=2^3 modulo 5 and B=3h modulo 4,
b/a=1 modulo 5. Writing b/a=1+5z modulo 25 gives (b/a)^5=1 modulo 25.
Consequently

    D/a^5 = 16(b/a)^5-1 = 15 modulo 25,

so v5(D)=1. The five-term sum in C(w) is 0 modulo 5, while
c=3^h-2^h=-2*2^h modulo 5 is nonzero because h is odd. In particular
5|C(w) and 5 does not divide d. This uses the full source prime power,
not merely the radical of a larger source 5-part.

**Complete clock classification.** The only eligible lags are
t=h,2h,3h,4h. At t=ah, 1<=a<=4, their clock levels are aB and aB+4.
For a nonmultiple t=ah+b0, 0<b0<h, a window contains either a or a+1
of the five marked last exponents. For a=0 or a=4 there are three distinct
clock levels. For 1<=a<=3 the four combinations of marked-exponent count
and inclusion of the exceptional +4 give at least three levels. Possible
coincidence of the middle two values still leaves three. Hence such a lag
cannot have exactly two levels. This counts every lag, not only block lags.

**Every eligible interpolation fails.** Modulo 5, the length-h source
exponent pattern is exactly u at every block, since the exceptional +4
does not alter a power of 2. Every h-step multiplier is a/b=1 modulo 5.
At one anchor its translation is d c/b, which is nonzero modulo 5.
Rotating the h-block scales its carry by a 2,3-unit, so the translation
is nonzero at every anchor. For t=ah its translation is a times this
nonzero residue, still nonzero for a=1,2,3,4. Thus

    X_j-X_(j-t) != 0 modulo 5  for every phase and eligible lag.

Each interpolation has g=4 and r in {1,2,3}. Its reduced modulus is 15,
5 or 15, respectively, all divisible by 5. No target is integral. Nevertheless
rho=2^(aB)/3^(ah)=1 modulo 5, k=v5(D)=1, and K/gcd(t,K)=5.
The automatic-resonance proof requires 5 not to divide K/gcd(t,K),
which fails here. In general, for p^k dividing the lag modulus, the
automatic proof requires rho=1 modulo p^k, k<=v_p(D), and
p not dividing K/gcd(t,K).

**The normalized minimum is unbounded.** Let alpha=log2(3), which is
irrational. Restrict h=4n+1 and B=4m+3, so the required congruence is automatic.
Density of the irrational rotation n alpha modulo 1 gives arbitrarily large
n,m with

    epsilon = 5B+4-5h alpha = 20m+19-(20n+5)alpha -> 0 from above.

For completeness, density here is the elementary pigeonhole consequence:
fractional parts of multiples of an irrational have arbitrarily small nonzero
differences; multiples of such a difference approximate every point of the
unit circle, and deleting finitely many terms or translating the orbit preserves
density. It applies to the fixed translated target above. We may take h large,
so E>1 and A<2K also hold.

For every rotated positive exponent word, C(sigma^j w)>=3^K-2^K, the value
with every prefix exponent as small as possible. Therefore

    min_j X_j/d >= (1-(2/3)^K)/(2^epsilon-1) -> infinity.

Thus no fixed normalized minimum floor repairs this forcing-independent lag
claim. The sequence consists of explicit rational unit cycles, realized as
integer cycles at their native forcings; it asserts no ordinary cycle.

**Exact examples.** All literal source and target edges, every lag, actual
source primitivity, the source 5-cancellation and all target denominators were
checked for (h,B)=(3,5),(11,17),(1769,2803). The last has

    (K,A)=(8845,14019), gcd(K,A)=1,
    min X > 474d,

and all twelve target rows have reduced denominator exactly 5. The lower
bound (3^K-2^K)/D alone exceeds 215 there. Window checking uses the ten
points where a marked exponent enters or leaves, instead of a quadratic
scan; the written clock classification covers the infinite family.

**Controls.** This belongs to the no-half branch: K is odd, so there is no original equal half.
It consumes multiplier 3, the congruence 3=-2 modulo 5, and positive D,d.
The positive 3x-1 controls fail this sign domain, negative unit cycles fail
positivity, and the multiplier-five controls do not satisfy this modular
argument. The conclusion is rejection of the specified interpolation, not
exclusion of any of those actual cycles. The original rational p=186793,
failed inverse, and denominator-7/3/139 projections remain separate controls.

Resonance alone loses an additive translation around a residue
cycle of length p. The full source cancellation can pay exactly that one lap
while a shorter lag still sees nonzero translation. An ordinary floor does
not recover the lost residue. The theorem leaves other lags on other words,
non-lag rewriting and ordinary global cancellation completely outside its
obstruction.


The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|retained replay]] reconstructs the three examples and checks every eligible lag and every literal target edge.
