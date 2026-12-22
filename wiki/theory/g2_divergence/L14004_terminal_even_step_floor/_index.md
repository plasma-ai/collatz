---
name: theory/g2_divergence/L14004_terminal_even_step_floor
desc: |
  An odd integer within the terminal tolerance forces
  at least (log2 a)^2/100000 even steps for a >= 2^10000,
  uniformly in the start. At offset zero this bounds
  the reciprocal weight of short arrivals.
tags: []
sources: []
id: L14004
statement: |
  Use the positive shortcut T and binary logs. Let v be a
  positive integer, L an odd integer and a an integer >= 2^10000.
  Count s_a odd departures from v in a steps. Whenever
  |3^(s_a) L - 2^a T^a v| <= 2^a, the even count e=a-s_a
  is at least E=ceil((log a)^2/100000). Under the same
  condition, if e <= a^(1/4), at least E maximal runs of
  even departures meet [ceil(a^0.39),a). For positive integer y let
  Q_a(y) sum 1/v over T^a v=y. Put b=3/2. If some integer
  K has 0 < 3^K - 2^a y <= 2^a/3 at that duration then
  Q_a(y) <= 19 b^a 3^(-E)/y.
  For y tending to infinity put ell=log_b(log y).
  For fixed 0<c<log_b(3)/100000 and P>0, the sum of Q_a(y) over
  all such crossings with 0 <= a <= ell+c(log ell)^2
  is O_(P,c)((log y)/(y ell^P)). The same holds for
  |Q_a(y)-Q_(a+1)(y)|. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13534, L13555]
created: 2026-12-16T15:05:13Z
updated: 2026-12-16T15:09:59Z
---

# theory/g2_divergence/L14004_terminal_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14004_terminal_even_step_floor/_proof|_proof]]: A quadratic polynomial gives rational agreement at many
scales. Two orders of approximation then count even
steps in disjoint earlier intervals.

***

**A constraint at the end of a segment forces even departures
without any bound on its starting value.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers without
stopping at one. Write $s_a$ for the number of odd terms among
$v,Tv,\ldots,T^{a-1}v$. Use binary logs unless a base is shown.

**Two inputs.** For every positive integer $v$, odd integer $L$
and integer $a\ge 2^{10000}$,
$$
 |3^{s_a}L-2^a T^a v|\le2^a
       \quad\Longrightarrow\quad a-s_a\ge(\log a)^2/100000.       \tag{1}
$$
Neither input has a size restriction. In fact, write
$e=a-s_a$, $E=\lceil(\log a)^2/100000\rceil$. Under the
hypothesis in (1), if $e\le a^{1/4}$ then at least $E$
maximal runs of even departures in the segment
meet $[\lceil a^{0.39}\rceil,a)$. A run is a nonempty interval
of consecutive dates with even inputs.

Oddness matters. For $a\ge2$,
$v=2^a-2$ has one even departure followed by $a-1$ odd ones,
so $T^a v=3^{a-1}-1$. Taking $L=2^a$ gives equality in the
hypothesis with just one even departure at every length.

**Offset zero.** Put $b=3/2$. At a positive integer $y$ let
$Q_a(y)=\sum_{v\ge1,\ T^a v=y}1/v$. Call $a\ge0$ a crossing
at $y$ if some integer $K$ gives
$$
                 0<3^K-2^a y\le2^a/3.                            \tag{2}
$$
At every such integer $a\ge2^{10000}$, with
$E=\lceil(\log a)^2/100000\rceil$,
$$
                 Q_a(y)\le 19 b^a 3^{-E}/y.                      \tag{3}
$$
As $y\to\infty$ put $\ell=\log_b(\log y)$. For each fixed
$0<c<10^{-5}\log_b3$ and $P>0$, including crossings at smaller durations,
$$
 \sum_{\substack{0\le a\le\ell+c(\log\ell)^2\\a\ {\rm satisfies}\ (2)}}
       \big(Q_a(y)+|Q_a(y)-Q_{a+1}(y)|\big)
       \ll_{P,c}\frac{\log y}{y\ell^P}.                            \tag{4}
$$
These bounds include periodic targets.

## Significance

In [[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|the comparison of odd counts and shortcut times]],
the shortcut row at odd depth $K$ uses duration
$\lceil K\log 3-\log y-z\rceil$ at offset $z$. Moving from zero
to $\log(1+1/(3y))$ changes $a+1$ to $a$ exactly at (2).
The open end at zero and closed end at the other offset come
from the ceiling. Thus (4) bounds the total absolute change
from these durations before any cancellation across rows.

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|The even step bound from the starting bit length]]
counts even terms in long segments from a fixed input.
Here $v$ may be arbitrarily large compared with $a$. The last
value instead gives a real approximation. At each of many
scales a quadratic relation turns that approximation into
agreement with a small rational modulo a power of two.

## Standing

Author-recorded at tier 0.

**Dependency roles.**
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|L13534, proof sections 1 to 3]]
supplies the segment identity, the grid construction and
the polynomial pairs at two orders.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a)]]
handles the signed rational in the earlier interval. The
proof also gives the two orders for these parameters.

## How to verify

Check that a single box gives many distinct scales. At each
scale check the degree cost at the real place and the loss of
precision on dividing at two. In the earlier interval charge
the rational denominator only at evaluation. In (3) count the
possible deficits separately at each even count.

## Roadmap

- [ ] Bound the changes from longer durations at offset zero on
  a fixed escaping path. The factor $b^a$ in (3) still grows
  faster than the saving $3^E$.
