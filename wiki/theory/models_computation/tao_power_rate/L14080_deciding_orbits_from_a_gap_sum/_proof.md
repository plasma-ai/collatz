---
name: theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum/_proof
desc: |
  Bound late terms by covering the compact null sets
  at the small tilted minima. Subtract other terms
  to enumerate the units with a positive contribution.
tags: []
sources: []
created: 2026-12-17T21:28:39Z
updated: 2026-12-17T21:28:39Z
---

# theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum/_proof

[[theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum/_index|..]]

***

## Effective tail of the gap sum

Use the odd return $S$ and $f(x)$ from
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof|L13827]], the negative
sum of logarithmic corrections before first visiting the least
odd cycle site or forever on escape. A positive $g_x$ is the
length of the gap starting at $f(x)$, taken modulo the
logarithmic cycle period in a cyclic component. These open
intervals are disjoint in a given component even when lifted
to start at their specified real representatives. Each
component contributes strictly positively, and a cycle with
$m$ odd sites and duration $h$ contributes $h\ln2-m\ln3$.

For each $x$, let $v$ be its first tilted minimum, minimizing
$2^{i/128}T^i x$. Use (6) and (7) of
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|L13826]].
All $x$ with this particular $v$ lie in one component. We have
$$
 f(x)= f(v)+\ln(1-Y/v),\qquad
 Y\in E_{1/128}(v),\qquad 0\le Y\le B,\qquad
 B=\tfrac13\sum_{i\ge1}2^{-i/128}.
$$
The reverse odd sites $x_i$ on this prefix satisfy
$x_i\ge 2^{i/128}v$ by the tilted minimum. Therefore
$$
    -\ln(1-Y/v)=\sum_i\ln(1+1/(3x_i))\le B/v.
$$
In particular $1-Y/v\ge e^{-B/v}>2^{-130}$ since $B<86$.
For each $v$ the sum of the gap lengths is at most
$(B+1)/v$, using $x\ge v$. This step uses disjointness
only in one component.

The tail over $v>2^b$ is effectively small. Indeed $v$
is its own tilted minimum. For $2^l\le v<2^{l+1}$ let
$J_l(v)$ count its odd departures in the first $l$ steps.
Expanding the affine formula as in L13826 gives
$$
             2^{127l/128}\le T^l v <3^{J_l(v)+1}.
$$
For all sufficiently large $l$ this forces $J_l>5l/8$.
An effective starting index is any integer strictly above
$\theta/(127/128-5\theta/8)$, where $\theta=\log_2 3$.
The parity bijection and the binomial bound give a sum
of reciprocals at most $\exp(-l/32)$ on that shell.
The geometric tail multiplied by $B+1$ suffices.

For each remaining $v$ use compact nullity of $E_{1/128}(v)$
in L13826. It has computable finite interval covers of arbitrarily
small total length. Here are details to make effectiveness explicit.
For positive gaps with sums $H_i$ in reverse order let
$w_i=3^i2^{-H_i}$ and $Y_i=\sum_{t=1}^i w_t/3$.
At depth $j$ check admission $Y_i=v\bmod 3^i$ and
$w_i^{128}\le2^{-i}$ by rational arithmetic. Restrict the gaps to
at most $K$. Keep every partial offset through depth $j$,
including zero. After a first larger gap the omitted terms
through depth $j$ sum to at most $j3^j 2^{-K}$, and all
later terms sum to at most $\tfrac13\sum_{i>j}2^{-i/128}$.
Enlarge all retained points to the right by a rational upper
bound on this total error tending to zero for $K=j^2$.
These finite closed unions cover the closure. Since their
centers belong to the compact null set, the lengths after
merging overlapping intervals tend to zero. Search until
the desired rational bound holds.

For a cover of total length $a_v$ with $n_v$ intervals,
clip to $[0,(1-2^{-130})v]$. The map from $Y$ to $f(x)$
has derivative of absolute value at most $2^{130}/v$ there.
Mapping and translating costs at most $2^{130}a_v/v$
in length. Each gap from a source $x>X$ fits in
the resulting cover extended to the right by $1/(3X)$.
By disjointness the total such length for this $v$ is at
most $2^{130}a_v/v+n_v/(3X)$. The unknown $f(v)$ has
disappeared.
Choose the shell cutoff, the finitely many covers, then $X$
to make the three bounds arbitrarily small. This proves
the computable tail assertion without deciding any orbit.

## Reading one summand from the total

The finite minima of L13827 decrease and their logarithms
are computable. Suppressing an input once its path repeats
gives a decreasing approximation to its escape summand
after clipping. For a specified cycle, suppress a term of
$P$ as soon as that cycle is visited. This gives decreasing
approximations to the summands of
$$
                 P-(h\ln 2-m\ln3).
$$
Here the cycle itself must be supplied, or found by following
a given periodic start. These suppression tests need only
finite trajectories at each stage.

All three series, and each series with any single term omitted,
are upper semicomputable
by the tail bound. Use a rational outer bound
on the finite terms and the tail, increasing the precision
and the cutoff by dovetailing. Take running minima. Subtracting
the upper bounds for all other terms from a lower approximation
of the total gives lower approximations for any one summand.
Consequently the oracle enumerates all strictly positive
summands in the desired series.

On a given input, search for a meeting with any enumerated
unit, allowing different dates. In the escape test, also
search for a repeated state on the input. In the specified
cycle test, also search for entry into that cycle. The searches
are interleaved. The two outcomes are disjoint in each test.
Every component retained in the sum has a positive gap by
L13827, so one outcome is eventually witnessed. This proves
the assertions. In particular $P$ and the full sequence of
individual gap lengths are computably interconvertible by the
effective tail. The same is true for $A_L$ and the clipped
escape summands.

Upper approximations alone do not give this argument.

## Separating the cycle contribution

Since every $g_x<1$, L13827 gives
$$
      P-A_1=\sum_{v\ {\rm odd,\ periodic}}\ln(1+1/(3v)).
$$
Here periodic means that $v$ itself belongs to a cycle.
A decision procedure for escape decides periodicity. If
a start does not escape, iterate until a repetition and
test whether the start is in the repeated part.

Conversely the sum on the right is computable given the
periodic point predicate. In the shell $2^l\le v<2^{l+1}$
at most $2^l\exp(-l/50)$ points have $J_l(v)>3l/5$ by the
parity bijection. All others have $T^l v<3^{1+3l/5}$.
The map $T^l$ is injective on the union of the cycles.
Thus the contribution of this shell is at most
$$
       \tfrac13\exp(-l/50)+(3^{3/5}/2)^l.
$$
Both geometric series converge with computable tails.
This proves the two reductions in part 3.
