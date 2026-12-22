---
name: theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band
desc: |
  For strict arrivals at a prescribed time and odd count,
  the fraction skipping an intermediate band has a uniform
  limit. A fair walk gives the whole width function.
tags: []
sources: []
id: L14099
statement: |
  For positive shortcut T weight strict arrivals at odd u
  prime to 3 by u/x from start x, with every site r steps
  before arrival above 2^(r/128) u. Use binary logs.
  Set H=log(X/u), gamma=1-log(3)/2. Take H tending to
  infinity, duration l>=(1/gamma+eps)H and odd count
  j=l/2+O(sqrt(l)), for fixed eps>0. For 0<=d<=1 the
  fraction avoiding (X,2^d X] tends uniformly to
  1-c(d)/gamma. For the fair walk S with increments
  -1 and log(3/2), c(d) is the integral over 0<t<=d of
  the probability that t+S never revisits (0,d].
  At d increasing to 1 the limiting fraction is asymptotic
  to (1-d) times Pr(S stays strictly negative after time
  zero)^2/(2 gamma). For fixed log(3/2)<d<1 each unit
  class mod 3 retains at least 1/16 in lower limit among
  avoiding paths at their last site above X, which is divisible
  by four. An exact limit holds for visits to actual exit labels.
  Without prescribing j the limits persist. Omit paths never
  above X when taking the conditional residue fractions.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14006, L14029]
created: 2026-12-18T05:26:11Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|_proof]]: Count all visits with a finite window of parity bits.
Retain the odd count in the renewal sum. Cut at a tilted
minimum and then count last visits.

***

**The cost of skipping a height band has a limit even with
the duration and the odd count fixed.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ and binary logs. Put
$\theta=\log 3$, $\beta=\theta-1$ and $\gamma=1-\theta/2$.
A strict arrival from $x$ at $u$ has $T^l x=u$ and
$$
             T^i x>2^{(l-i)/128}u\qquad(0\le i<l).
$$
Use all positive starts, weighted by $u/x$. Let $u$ be odd
and prime to three, $H=\log(X/u)\to\infty$. For fixed
$\epsilon,A>0$ take any duration $l$ and number $j$ of odd
departures satisfying
$$
             l\ge(\gamma^{-1}+\epsilon)H,\qquad
             |j-l/2|\le A\sqrt l .
$$
Fractions below are relative to the total strict weight
at these counts, positive for large $H$.

Start $S_0=0$ with independent increments $-1,\beta$, each
with probability $1/2$. Define
$$
 c(d)=\int_0^d\Pr(t+S_i\notin(0,d]\text{ for every }i\ge1)\,dt,
 \qquad F(t)=\Pr(\sup_{i\ge0} S_i\le t).
$$
**Band.** The fraction with no site in $(X,2^d X]$ tends to
$$
        B(d)=1-c(d)/\gamma,\qquad 0\le d\le1.                  \tag{1}
$$
The error is $o(1)$ uniformly in $u,l,j,d$ in this range.
For $\beta\le d\le1$,
$$
 B(d)=\frac1{2\gamma}\int_d^1 F(z-d)F(1-z)\,dz.
 \qquad
 B(d)\sim \frac{F(0)^2}{2\gamma}(1-d)\quad(d\uparrow1).        \tag{2}
$$
Here $F(0)>0$. The asymptotic takes the limit in $H$ first.

**Residues on avoidance.** Fix $\beta<d<1$. Among the
avoiding arrivals take the last site above $X$. Its fractions
in classes one and two modulo three have limits at least
$1/16$ and $5/64$, respectively. The site is divisible by four
for all sufficiently large $H$.

**Exit labels.** Mark every possible first exit from $[1,X]$
starting inside. These are the sites in $(X,(3X+1)/2]$
congruent to two modulo three. A visit counts regardless
of how the path arrives. Put $R_0=2$ modulo three. On a
$-1$ increment negate the residue and on a $\beta$ increment
reset it to two. The fraction **hitting** a mark tends to
$$
 \frac{2}{3\gamma}\int_0^\beta
  \Pr\left((t+S_i,R_i)\notin(0,\beta]\times\{2\}
                 \text{ for every }i\ge1\right)dt.             \tag{3}
$$
This constant is strictly between zero and one.

All these limits also hold at the same durations without
specifying the odd count. For residue fractions then condition
on avoidance **and** a visit above $X$. Paths never above $X$
have vanishing relative weight.

## Roadmap

The error in (1) is absolute. Take $u=5$, $X$ a large power
of two and $2^d=2-1/(2X)$. At the indicated central counts
the start is above $2X$. On avoidance the last site above
$X$ would have to be $2X$, which cannot reach five. Thus
one cannot infer a relative estimate for arbitrary $d$
approaching one. See [[theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_index|L14100]]
for the criterion near full width.

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
pools strict arrivals over times.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
and [[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029]]
supply the strict row comparison. The limits here describe
visits along paths conditioned on arrival. They leave open
whether a specified positive start can escape.
