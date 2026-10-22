---
name: theory/g0_cycles/L935_off_f_green_branch_obstruction/_proof
desc: |
  Thirty-three literal paths give a lower bound on one incoming
  Green branch. A complete source census bounds the other branches,
  and a summable height tail pays every omitted source and visit time.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L935_off_f_green_branch_obstruction/_proof

***

Write `n=425645`, `z_*=283763`, `N=150000000`, and `s0=5/2`.
The literal orbit from `n` reaches one without returning to `n`;
the evidence checks this directly. Therefore a positive odd source
can visit `n` at most once. If it reaches `n` after `t` odd steps
with exponent sum `A`, put

\[
 h(z,n)=\frac{3^t}{2^A}
       =\frac nz\prod_{i<t}\frac{3U^i(z)}{3U^i(z)+1}
       \le\frac nz.                                      \tag{1}
\]

This is the literal path identity of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]].
It includes every actual source, whatever its first-arrival time.
Separate the empty path and the incoming branch through `z_*`:

\[
 V_s(n)=1+A_s+E_s,\qquad A_s=(3/2)^s V_s(z_*).             \tag{2}
\]

Here `E_s` is the sum of `h(z,n)^s` over sources whose last
predecessor of `n` differs from `z_*`.

## An exact lower bound on the dominant branch

The retained asset lists 33 distinct positive odd sources, their exact
first-arrival lengths and exponent sums, and an integer `k_z` with

\[
 k_z^2\le 1024^2 h(z,n)<(k_z+1)^2.
\]

Each literal path has last predecessor `z_*`, and every displayed
`h(z,n)` is greater than one. Thus, for all real `s>=5/2`,

\[
 A_s\ge\sum_{z\text{ listed}} h(z,n)^s
 \ge\sum_{z\text{ listed}}h(z,n)^2\frac{k_z}{1024}
 >5800000>5750000.                                    \tag{3}
\]

The final sum and all its input conditions are checked in exact
rational arithmetic. For example, the source `1819` has `t=22`
and `A=27`; the source `2047` has `t=20` and `A=24`. The other
31 paths are not inferred from these two examples: they are all
replayed from their distinct sources.

## A complete upper bound on the complement

The finite census classifies every positive odd source at most `N`
by literal forward iteration with memoization. Known classes are:
reaches one without visiting `n`, reaches `n` through `z_*`,
reaches `n` through another predecessor, and the empty path at `n`.
An unclassified orbit is followed until it reaches a classified value.
Its predecessors then inherit the class, except that the edge into
`n` determines which incoming branch was used. Every assignment is
therefore justified by an actual finite path to a known class.
Exhausting a step cap fails the checker; it never assigns a class.

There are exactly 86 nonempty off-branch sources in this domain.
Their least value is `1135053>n`. The asset retains all 86 sources
with their first-arrival lengths, exponent sums and last predecessors;
the checker compares the whole recomputed list, not just its size.
It separately replays every listed path and verifies

\[
 \sum_{z\text{ listed off branch}}h(z,n)^2<\frac15.     \tag{4}
\]

All these factors `h` are less than one by (1). Every omitted
source exceeds `N>n`, so its factor is also less than one.
Consequently `E_s<=E_(5/2)` for all `s>=5/2`. The finite
part is bounded by (4), since `h^(5/2)<=h^2` when `0<h<1`.
The infinite part is bounded without any orbit-entry assumption:

\[
 \begin{aligned}
 E_s&\le\frac15+n^{5/2}\sum_{z>N\atop z\text{ odd}}z^{-5/2}\\
 &\le\frac15+\frac{n^{5/2}}{3(N-1)^{3/2}}\\
 &\le\frac15+
       \frac{425645^2\cdot653}{3\cdot149999999\cdot12247}
 <\frac15+\frac{43}{2}<22.                            \tag{5}
 \end{aligned}
\]

The integral comparison uses intervals of length two beginning at
`N-1`. The square bounds `425645<653^2` and
`12247^2<149999999` justify the rational upper enclosure in
(5). The comparison with `43/2` is exact integer arithmetic.
Nonperiodicity of `n` ensures that an omitted source contributes at
most once. Thus (5) pays all omitted source heights and all times,
including paths that leave the finite height interval before arriving.

## The full branch and every power

Equations (2), (3) and (5) give

\[
 \frac{A_s}{V_s(n)}
 =1-\frac{1+E_s}{A_s+1+E_s}
 >1-\frac{23}{5750000}
 =\frac{249999}{250000}.                              \tag{6}
\]

Also, for `s>=5/2`,

\[
 e^{-s/600000}\le\frac1{1+s/600000}
 \le\frac{240000}{240001}<\frac{249999}{250000}.       \tag{7}
\]

For completeness let `x_a=(3/2^a)^s V_s(R_a(n))`. L902 gives
`sum_a x_a=V_s(n)-1<infinity`, so for `r>1` the full sum
`sum_a x_a^r` converges and equals `T_(rs)(V_s^r)(n)`.
Its `a=1` summand alone is `A_s^r`. Dividing by `V_s(n)^r`
and using (6)--(7) proves the powered inequality.

Finally, `425645` is outside `{1,3,...,199999}`. Hence a
uniform adequate branch or powered-row bound outside that precise
set is impossible throughout the stated base-exponent range. No
conclusion about smaller `s`, all larger finite exceptional sets,
or a fixed-root asymptotic rate follows from this single transient.
