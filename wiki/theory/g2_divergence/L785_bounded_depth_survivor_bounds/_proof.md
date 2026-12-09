---
name: theory/g2_divergence/L785_bounded_depth_survivor_bounds/_proof
desc: |
  Parity-cylinder injection proves occupancy and total reciprocal mass;
  the Kummer telescope and the Syracuse growth bound prove the Cesaro
  estimate; finite reciprocal mass gives eventual supercriticality on
  every divergent tail.
tags: []
sources: []
created: 2026-10-20T19:53:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L785_bounded_depth_survivor_bounds/_proof

## Parity prefixes and occupancy

Two integers with the same first `j` shortcut parities are congruent
modulo `2^j`. Induct on `j`: their first parity is the same, and their
first images differ by `3^b(x-y)/2`, where `b` is that parity. Applying
the induction hypothesis to the images and using that `3^b` is odd
gives the congruence. Conversely, congruence modulo `2^j` gives the
same first `j` parities by the same induction. Thus each interval of
`2^j` consecutive integers realizes every length-`j` parity word
exactly once. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For odd `x`, write `x+1=2^t u`, with `u` odd. If `t>=2`,

\[
 T(x)+1=3(x+1)/2=3\cdot2^{t-1}u,
\]

so `T(x)` is odd and its depth is `t-1`. At `t=1`, `T(x)` is
even. Hence a run of consecutive odd shortcut steps starting at `x`
has length exactly `v_2(x+1)`. Every parity prefix starting from
`m in S_B` therefore avoids `1^(B+1)`.

Map `S_B intersect [2^j,2^(j+1))` to its length-`j` parity prefixes.
The congruence just proved makes this map injective, including `j=0`.
Its image lies among the `F_B(j)` avoidance words. This proves (a)'s
occupancy assertion. Multiplying each block count by `2^(-j)` and
summing bounds the reciprocal mass of the whole set.

For completeness, every finite avoidance word has a unique decomposition
into blocks `1^r 0`, with `0<=r<=B`, and a final run of at most `B`
ones. Therefore its generating function is

\[
 G_B(z)=\sum_{j\ge0}F_B(j)z^j
 =\frac{1+z+\cdots+z^B}{1-z-\cdots-z^{B+1}}.
\]

This identity can be evaluated at `z=1/2`: after every block of
`B+1` new positions at least the all-ones extension is forbidden, so
the weighted block growth is at most `1-2^(-(B+1))<1`. The series
converges, and direct evaluation gives `G_B(1/2)=2^(B+2)-2`.

## The carry telescope

Put `s_i=s_2(x_i)`. Each binary carry replaces two units at one
column by one at the next, so counting carries by column gives

\[
 c_i=s_2(2x_i)+s_2(x_i+1)-s_2(3x_i+1).
\]

The trailing `t_i` ones yield `s_2(x_i+1)=s_i+1-t_i`.
Removing trailing zeros from `3x_i+1` leaves its digit sum unchanged.
Thus

\[
 s_{i+1}=2s_i+1-t_i-c_i,\qquad
 \sum_{i<n}(s_i-c_i)=s_n-s_0+\sum_{i<n}(t_i-1).                 \tag{1}
\]

An odd Syracuse step has denominator at least two, whence

\[
 x_{i+1}+1\le(3x_i+1)/2+1=\tfrac32(x_i+1).
\]

It follows that `x_n+1 <= (3/2)^n(x_0+1)`. The binary digit sum
is at most bit length, so

\[
 \limsup_{n\to\infty}s_n/n\le\log_2(3/2).
\]

Divide (1) by `n` and use `t_i<=B`. This proves the stronger bound
`B-1+log_2(3/2)=B-log_2(4/3)`. The final strict comparison follows
from the exact integer inequality `2^317>3^200`, equivalent to
`log_2(4/3)>83/200`.

## Divergent tails

Let `z_t=T^t(x_0)`. A divergent orbit never repeats an integer,
since a repeat makes its future periodic. Its odd points are distinct
members of `S_B`, so (a) implies `sum_(z_t odd) 1/z_t < infinity`.
For any fixed tail base `r`, literal multiplication of shortcut steps
gives

\[
 \frac{z_{r+N}}{z_r}
 =\frac{3^{O_r(N)}}{2^N}
   \prod_{\substack{r\le t<r+N\\z_t\text{ odd}}}
       \left(1+\frac1{3z_t}\right).                         \tag{2}
\]

The products are bounded above by the exponential of the convergent
reciprocal sum divided by three, and bounded below by one.
Since `z_(r+N)` tends to infinity, (2) forces
`3^(O_r(N))/2^N` to tend to infinity. This is exactly (c), for
every fixed real `W`. No uniform bound in the initial value, tail
base, or depth ceiling is needed or asserted.
