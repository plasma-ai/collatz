---
name: theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_proof
title: "The real remainder and the ordinary-source line"
desc: "Consecutive cancellations give a rational remainder bound, while the cone gives an explicit relative lower bound for Q."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# The real remainder and the ordinary-source line

***

Use the notation of the [statement](_index.md), and write $S_\infty$ for the
**real** value of $F(z)$. Positivity and a geometric tail give

$$1<S_\infty\le1+z+\frac{qz^2}{1-q^2z}<2.$$

The canceled coefficients leave degrees $m=M+n+1+a$, $a\ge0$.
Completing the square in $k$ gives, for $0\le k\le2n$,

$$kM+\binom{m-k}{2}\ge\frac{M^2+M}{2}+Mn-\frac18+Ma.
$$

Dropping the nonnegative $C_{m-k}$ and summing absolute values over $k$
and $a$ therefore proves

$$|S_\infty Q(z)-P(z)|\le N\rho,\qquad
\rho=\frac{(2n+1)q^{40n^2+4n-1}z^{9n+1}}{1-t}.$$

The exponent rounded down to an integer makes this bound larger. If
$|Q(z)|>N\rho/126$, then $|P(z)/Q(z)-S_\infty|<126$. Since
$1<S_\infty<2$, this excludes every integer $w\ge129$ and every
$w\le-127$. This is a real estimate on a rational pair, independent of
the value of the infinite series in $\mathbb Q_2$.

For the cone condition, let $h$ be the first nonzero index. It gives
$|Q(z)|\ge |r_h|t^h/2$ and
$N\le |r_h|t^{-(d-h)}$, hence

$$\frac{|Q(z)|}{N}\ge\frac{t^d}{2}.$$

In fact

$$\frac{\rho}{t^d}
=\frac{(2n+1)q^{24n^2+4n-1}z^{7n+1}}{1-t}<1<63.$$

The displayed expression is less than one at $n=1$, by direct rational
comparison, and its successive ratio is at most $(5/3)q^{76}z^7<1$;
the denominator ratio makes it smaller. This proves the strict real-gap
condition. Also $t<1/2$ for every $n\ge1$. Thus $|r_0|>3tN$ and
$|Q-r_0|\le Nt/(1-t)$ give $|Q|>Nt$. Since $\rho<t^d\le t$,
this is more than enough for the same condition.

Now suppose the two-adic value of the **same** series is the ordinary
integer $w$ in one of the stated ranges. L4470 gives integers
$A=3^EP(z)$ and $B=3^EQ(z)$ with

$$\max(|A|,|B|)\le5N3^E,\qquad v_2(Bw-A)\ge V.$$

The real-gap argument makes $Bw-A\ne0$. Along cofinal supplied orders with
unbounded paid margin, eventually

$$0<|Bw-A|\le(|w|+1)5N3^E<2^V\le2^{v_2(Bw-A)},$$

contrary to divisibility of a nonzero ordinary integer. This is the
integrality step. No formal binary word supplies it by itself.

The accelerated positive source in L4467 has $w=1+b_0\ge129$;
reflection gives $w=1-b_0\le-127$. The reflection is harmless for this
restricted growing-run family. Native $3x-1$ cycles have bounded periodic
run lengths and are outside it. At multiplier five the same coefficient
algebra has a different complete denominator price; the ternary paid bound
cannot be imported. Uniform production of a real-gap vector remains open.
