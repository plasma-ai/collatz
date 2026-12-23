---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/terminal
title: "Terminal dates for a visit pack at level 135000"
desc: |
  Choosing the terminal date before comparing the active masses
  allows a discrepancy of 13119 at a smaller clock level.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T20:57:32Z
---

# Terminal dates for a visit pack at level 135000

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

For the [adaptive count](adaptive.md), assume the [visit pack](inputs.md)
on every representative $t\ge1024$ of the [common family](continuation.md)
for $N\ge2^{135002}t$. Use distinct valid words ending in odd
sources with total weight at least $3/2^{266}$. For each word
require $0\le Y\le1$, $t<wN\le2.5t$ and $2D-B\le13119$ with
the offset $Y$ and weight $w$ of the pack. These are the
requirements at levels $135000$ and above.

The [deadline proof](deadline.md) applies with
$13119,13120,13121$ in place of $26119,26120,26121$ and with
$r\le80000$, since $2r+1<2^{18}$. In particular, $\log t\ge
13121+.41504r$ gives at least $N2^{-266}/t$ starts meeting
both deadlines. Disjointness follows by incomparability.

## Origin of the pack hypothesis

With $\operatorname{clockLevel}(N,t)=\log_2(N/(9/4)/t)$ the
size hypothesis leaves level at least 135000. The calculation
below describes how the [calendar](early.md) and the cited
comparison laws are used at these levels. The numerical replay
prices the errors. The implication on the claim card assumes
the pack itself.

The earlier proof used the active distribution at date 144. At
lower levels the needed horizon $K$ can already have passed by
that date. Instead we choose the terminal date first, normalize
the scalar induction there, and allow a larger comparison error
on the last few dates where the time test has little smoothing.

## Earlier terminal dates

Keep the [active notation](deadline.md) and the
[weighted comparison](weighted.md).
Take $123\le j\le144$ and
$$
 u=d_{j+3}\le K\le v=d_{j+4}.
$$
The range of horizons so obtained is $354678\le K\le994898$.
Let $Y_i$ denote the power ledger in real units. The
[scalar induction](early.md) gives
$$
 z=M_j/Y_j\ge1,\qquad M_i\le zY_i\quad(84\le i\le j).
$$
Indeed after date 67 the ratios $M_i/Y_i$ are nondecreasing.
Here $M_i$ includes bookings and the raw active mass at $i$
is at most $M_{i-3}$. All these statements apply to every
allowed decreasing continuation of the seed weights.

Write $m_i=d_{i+3}-d_i$, $n_i=d_{i+4}-d_i$, $N_i=|I_i|$,
$U(s)=1_{s<2K-13000}$ and
$$
 L_i=A_i(m_i,W_{K-d_{i+3}}U) \qquad(87\le i\le j).
$$
For $87\le i<j$ the one-step comparison gives
$L_{i+1}\le L_i+z e_i$ with these choices of price.

* When $u-d_{i+4}\ge16000$, use the [weighted price](weighted.md)
  $e_i(u)$ there. It is nonincreasing in the horizon.
* Otherwise use the [all-times price](deadline.md)
  with $c=34$, $N_i$ times and raw mass bound $Y_{i-3}$.
  Call this price $a_i$. It applies to every test in $[0,1]$,
  including $W_{K-d_{i+4}}U$, since $K\ge d_{i+4}$.
  The retained term actually scales by $\sqrt z\le z$.

The active mass excludes bookings, and extension without deletion
upper bounds the next active mass for this nonnegative test. Thus
this direction of the comparison requires no deletion allowance.

At the initial date 87 use the [early estimate](weighted.md)
with the same first cutoff $2d_{90}-11800$. Put
$$
 b=\min(600,\lfloor\sqrt{u-d_{90}-600}\rfloor),\quad
 n=v-d_{90}-b,\quad
 p=\tfrac12+\frac{b-1}{2\sqrt n}\left(1-\frac{b^2}{3n}\right).
$$
Avoiding $U$ from the first cutoff or later has probability at
least $p$ under the remaining fair waits. Indeed, with
$n'=K-d_{90}-b$ the event of fewer than $n'+b$ marks in $2n'$
bits suffices, because $11800+2b\le13000$. The central binomial
estimate of that proof applies with $n'$ and its lower bound is
decreasing from $b^2\le n'$ to $n$. Consequently
$$
 L_{87}\le (1-p)zY_{87}+\epsilon,\quad
 \epsilon=.376(1+2m_{87}/852)/50000000 .
$$

## The last comparison

With $q=K-d_j$ in $[m_j,n_j]$, apply the all-times price $a_j$
to the **complement** $1-U$ at this partial precision. Projection
to $m_j$ gives $M_j-P_j-L_j$, where $P_j$ is the booked part.
Hence
$$
 P_j+A_j(q,1-U)\ge M_j-L_j-z a_j.
$$
This one comparison allows for the change in total unmarked mass
as well as the changed time test.

The high end $s>2K+170000$ costs at most
$\eta_j=.376 N_j/10^{12}$. In fact the upper displacement in
$I_j$ is at most 70000, so the $q$ further waits must exceed their
mean by over 100000. The binomial bound gives
$\exp(-100000^2/(2(2q+100000)))<10^{-12}$, and each time has
histogram cap $.376$. For $F=1_{[2K-13000,2K+170000]}$ we get
$$
 \frac{P_j+A_j(q,F)}{z}\ge
 Y_j-(1-p)Y_{87}-\epsilon-\sum_{i=87}^{j-1}e_i-a_j-\eta_j>.00412.
$$
The [rational checker](evidence/util/terminal.py) verifies this in each of the
22 date intervals. The smallest lower bound occurs at $j=124$.

## Conversion to visits

For $135000\le L=\operatorname{clockLevel}(N,t)<149999998$
take $K=\lceil(L+13001)/\gamma\rceil$, with
$\gamma=2-\log_2 3$. Then $K\ge354678$ since
$.416\cdot354678<135000+13001$, and the previous upper bound
$K\le d_{256}$ is unchanged. For $K\ge960000$ use the
[previous result](weighted.md).
For smaller $K$ use the new estimate.

In the [mid argument][mid] we only need the terminal inequality
at the chosen pair $j,K$. The [booking bound][book] uses
$j<253$, $d_{j+3}\le K$ and the upper bound on $\gamma K$.
The [last family bound][last] additionally uses $K\le d_{j+4}$
and the lower bound on $\gamma K$. Neither needs $j\ge144$.
As in the [clock conversion](deadline.md),
the two bounds on $\gamma K$ are $L+13001$ and $L+13002$.
The level is high enough for the [seed stopping test][stop]
and [padding][pad] since $4223<L-68$ and $100<L-68$.
Thus absence of a pack would bound the terminal mass by
$.00252+.00001$, contradicting the estimate. The late argument
is unchanged.

[mid]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidBound.lean
[book]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidStage.lean
[last]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidLast.lean
[stop]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidBook.lean
[pad]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidPad.lean
