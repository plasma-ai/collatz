---
name: research/g0_cycles/nonone_returns/clock_consumers
desc: "Bounded-clock periodicity, primitive lap ratios, pattern persistence and exact limits of rational capture diagnostics."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# research/g0_cycles/nonone_returns/clock_consumers

***

The [[theory/g0_cycles/L8619_bounded_clock_periodicity/_index|bounded-clock theorem]]
provides a conditional consumer for the
[[research/g0_cycles/nonone_returns/coupled_returns|source-conditioned coupled returns]].
Let the source have primitive counts $(K,A)$ and let a positive ordinary
target have bounded synchronous odd-count discrepancy. Its eventual
primitive counts are $(K',A')=\lambda(K,A)$, where
$\lambda\in\gcd(K,A)^{-1}\mathbb Z_{>0}$. When the source is paired,
$A<2K$, so the target limit cycle is nontrivial.

If the source is globally least at primitive rank $(A-K,b)$, then
$\lambda\ge1$. At $\lambda=1$, minimality gives $b'\ge A-K$, while
always $b'\le\sum(e_i'-1)=A-K$. Equality means every target exponent
is at most two. Consequently an exponent at least three in the
primitive limit cycle gives strict rank descent. Such an exponent in
the preperiod alone gives no descent.

The open construction must supply bounded clock and the required
primitive lap ratio together. Eventual periodicity alone pays neither
strictness nor $\lambda\le1$. On the rational source `002222211`, all
nine block-entry cuts under $U=34w+3$ reach the same primitive target
counts $(150,240)$, rank $(90,45)$, against source $(30,48)$ and rank
$(18,18)$. Thus the proposed all-cut repair of that specific entry fails;
its ratio is five. This is a rational calibration, not an ordinary
cycle or a universal obstruction.

## A fixed pattern cannot keep an unpaid intercept forever

Suppose an actual integer target follows one fixed native word $v$ of
counts $(K,A)$ for $m$ repetitions. Write $\rho=\rho(v)$ and
$\Delta=2^A-3^K$. At lap boundaries,

$$\Delta Y_m-\rho=\left(\frac{3^K}{2^A}\right)^m
(\Delta Y_0-\rho).$$

Both endpoints are integers, so $2^{mA}\mid\Delta Y_0-\rho$.
Unless this difference is zero, $mA\le v_2(\Delta Y_0-\rho)$.
If it is zero, the initial target already closes under that word.
For a closed-source chart $Y_0=pw_0+c_0$ with
$\Delta w_0=D$ and $E=\rho-pD$, the same integer is
$\Delta c_0-E$. A chart's dyadic denominator creates no additional
allowance. This exact observation controls one persistent pattern;
it does not select a sequence of changing patterns.

## Rational transients do not refute bounded clocks

The [[theory/g0_cycles/L8618_rational_r_entry_returns/_index|three complete R-entry returns]]
have finite preperiods and then the same primitive counts as their
sources. Their synchronous clock ranges are respectively
$[-490,0]$, $[-1680,0]$, $[-181,0]$. All are bounded forever: after
the transient, a common period has zero clock increment. Large finite
excursions are compatible with the bounded-clock hypothesis. A chosen
threshold such as four or half the source odd count has no theorem here.

Their sub-unit rational values show that those particular targets are
nonintegral. They imply neither that an ordinary analogous construction
must reach one nor that source-conditioned selection is impossible.
A uniform sub-unit consequence derived from an actual ordinary source
would itself be a contradiction. The R returns retain their stated
rational scope; they are eventual orbit returns, not uniform formal
one-lap identities.

Equal denominators do not force equal real period slopes. The positive
cycle through $23/5$ has word `122`, while $1/5$ has word `3`.
The common denominator is five; their counts are $(3,5)$ and $(1,3)$.
Their synchronous discrepancy changes by $-4$ every fifteen T-steps.
A conductor congruence defines a lattice of possible counts, not a ray.

## Necessary harmonic balance

Every positive odd cycle satisfies

$$\sum_i\log\left(1+\frac1{3x_i}\right)=\log(2^A/3^K).$$

For two same-slope cycles the average of this strictly decreasing
function is equal. Repeat both to a common odd count and align their
actual states. Unless every pair agrees, the state ratios must occur
on both sides of one. This concerns actual states; it does not bound
chart slopes when intercepts are present, and supplies no selector.

The remaining construction is precisely a strict bounded-clock ordinary
target with controlled primitive lap ratio. Its conjunction on globally
least paired sources is equivalent to their exclusion by contradiction
and vacuity. No strictly weaker keystone is claimed. The
[[research/g0_cycles/nonone_returns/paired_return_order|balanced-antipode route]]
instead keeps both paths inside the same complete source.
