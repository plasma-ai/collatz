---
name: theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals/_proof
desc: |
  Cut before and after the interval. Average over roots for
  the typical law and force initial odd steps for attainment.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals/_proof

***

For [[theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals/_index|L15050]]
we use the notation of the statement.

## Cutting out an interval

Let $C=3/2$, $b_t=1+t/3$. At $t\le C$, L14177 gives the
upper rate $b_t$ and first visits give the lower rate.
Indeed the constant profile with $j$ near $Ht/(3+t)$ gives
$2^{Hf(j/H)+o(H)}$ strict visits. For an even root, remove
a bounded final path from an odd unit to that root and
adjust the count by one as in `ph_off_center`. Strict
visits to the larger intermediate unit give first visits
to the requested target. A multiple of three admits only
inverse doublings, so the upper bound extends to all roots.

For $t<C$ use L15025 for the exceptional weight at one
level. For $t=C$ apply its count bound where
$g(p)+p\log_2 C$ is near the maximum. The maximizing set
is $[1/3,1]$, and its pattern laws lie on $S$. Near this
set use half the tolerance by continuity. Off that
neighborhood the exponent is strictly smaller. Thus the
exceptional weight at length $m$ is at most $b_t^m2^{-c_1m}$
for large $m$. Split a path into the three pieces before,
inside and after the interval. In inverse order take the
largest possible weight over roots on the third piece,
then on the exceptional middle piece, then on the first
piece. This bounds the numerator by
$b_t^H 2^{-c_1\delta H+o(H)}$. Divide by the uniform lower
bound and sum over the intervals.

## Most roots and large weights

Use $s=\min(t,3p_* /(1-p_*))$ and $v=s/(3+s)$. Bound the
numerator by the weight on the full level, including returns.
There a word with $j>0$ ones occurs on the fraction
$(3/2)3^{-j}$ of unit
classes by the inverse congruence. The all-zero word occurs
everywhere. Thus the mean exceptional $s$-weight is at most
$(3/2)b_s^H$ times the exceptional probability for independent
bits of bias $v$. This probability is exponentially small.
Discard the at most $l-1$ windows crossing the cyclic join.
This changes the frequencies by $O(l/(\delta H))$. Group the
remaining windows by their starting point modulo $l$. In each
group they are disjoint, so the exponential bound for sums
of bounded independent variables applies.
Sum over the polynomial list of tests. Markov's inequality
gives the exponential saving at all but an exponentially
small fraction of the classes.

The lower rate at $t$ is $b_s(t/s)^{p_*}$, by constant profiles
approaching $v$ from below. When $s<t$ remove also the classes
admitting a path with $j>(p_*+\eta)H$. Their proportion is
exponentially small by the same mean and negativity of $f$.
Passing to $t$ in the numerator now costs at most
$(t/s)^{(p_*+\eta)H}$. Choose $\eta$ small enough to retain
a positive saving.

Above $C$ the total weight at $j\le(1-\eta)H$ is at most
$t^H(C/t)^{\eta H}2^{o(H)}$ by comparison at $C$. A single
path with $H-o(H)$ ones therefore suffices for the total
rate $t$ and that rate requires such a path. An exceptional
interval would use at least $\epsilon\delta H/l$ zeros.

## A common maximizing root

A return in $d\le H$ positive steps with $h$ ones would
give $(2^d-3^h)a_H=P$ with $0\le P\le3^d-2^d<a_H$, impossible.
At $j/H$ bounded away from zero and at most one third use
the first visit construction. At $j/H\to0$ use just $j$
initial inverse ones followed by doublings. For $j>H/3$
start with $r=\lceil(3j-H)/2\rceil$ inverse ones. At
$2^r3^{H-r+1}-1$, the remaining $n=H-r$ moves must have
$m=j-r$ ones with $0\le n-3m\le1$. For growing $n$ use
the first visit bound to get $C^{H-j}2^{o(n)}$ choices
to exponential order. For bounded $n$ one path suffices.
This proves the lower bounds along every convergent
subsequence. L15025 supplies the upper bounds and the
conditional whole-word law. At the critical weight each
layer with $j\ge H/3$ has probability $2^{-o(H)}$, allowing
the same interval exclusion.

The pruned tree agrees with that of $-1$ through depth $H$
by the congruence modulo $3^{H+1}$. At $-1$ an inverse odd
step fixes the root. Use the decomposition at the first
doubling in §8.1 of Bobčík's critical parity paper.
For $t>C$ divide the total mass by
$t^H$. The all-odd word contributes one, and a first doubling
leaving $r$ steps contributes $t^{-1-r}A_r(-2,t)$ for the
pruned total $A$. In forward order a path to $-2$ stays
at magnitude at least two. An odd step increases magnitude
by at least $4/3$, so the odd count is at most
$r\ln2/\ln(8/3)$. Compare with the total at $C$ to get
an exponentially convergent series. Its normalized terms
give the asserted limiting law.
