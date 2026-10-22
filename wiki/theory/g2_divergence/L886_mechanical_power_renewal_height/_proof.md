---
name: theory/g2_divergence/L886_mechanical_power_renewal_height/_proof
desc: |
  Two-sided conductor separation bounds the height of a small-lift
  square. Mechanical prefix balance keeps a long old power high,
  and an exponential comparison excludes every contained replacement.
tags: []
sources: []
created: 2026-10-21T02:20:58Z
updated: 2026-10-21T02:20:58Z
---

# theory/g2_divergence/L886_mechanical_power_renewal_height/_proof

## Heights of the proposed replacements

For `B>=1` and `1<=N<=B`, put
`M=max(2^B,3^N)` and `D=|2^B-3^N|`. The consumed measure from L328 is

\[
 |\log_2 3-B/N|>\frac1{360N^{143/10}}.
\]

Consequently, with `lambda=|B ln 2-N ln 3|`,

\[
 \lambda>\frac1{720B^{14}},\qquad
 \frac D M=1-e^{-\lambda}>\frac1{1440B^{14}}.       \tag{1}
\]

Here `ln 2>1/2`. For `0<lambda<=1`, use
`1-exp(-lambda)>=lambda/2`; for `lambda>=1`, use
`1-exp(-lambda)>1/2`. This argument treats both conductor signs.
Only the stated measure is used, not a converse assertion about
continued-fraction denominators.

For any binary word `v`, its carry obeys

\[
 0\le c_v=\sum_{i:v_i=1}2^i3^{\#\{j>i:v_j=1\}}
       <2^B3^N.                                         \tag{2}
\]

If its actual square at `z` has lift `q`, then
`(2^B-3^N)z=c_v+2^(2B)q`. Taking absolute values and using (1), (2),
and `M>=2^B` gives

\[
 z\le\frac{c_v+C2^{2B}}D
   <1440(C+1)B^{14}2^B.                                 \tag{3}
\]

If `N=0`, the carry is zero and `D=2^B-1>=2^(B-1)`.
The direct bound `z<=2C2^B` is smaller than (3). Thus squares of
all binary words are covered. Nothing here requires `q` to be nonzero.

For a cyclic mechanical word, every suffix of length `h` has at most
`Nh/B+1` ones. This follows by writing its count as a difference of
two ceiling values. Its multiplier is consequently at most
`3 max(1,3^N/2^B)`. Every odd step contributes one half of the
following suffix multiplier to `c_v/2^B`; there are at most `B`
such contributions. Therefore

\[
 \frac{c_v}{M}\le\frac32B.                              \tag{4}
\]

For an actual one-copy lift of absolute value at most `C`, (1) and
(4) give

\[
 z<1440B^{14}(3B/2+C)
   \le2160(C+1)B^{15}.                                  \tag{5}
\]

This proves part (a), including every rotation and both signs.

## The old event remains large throughout its halo

Translate the old starting time to zero and write `x=T^b(n)`.
Set `delta=2^A-3^K`, `D=|delta|` and `c=c_w`. The actual
repetition gives

\[
 \delta x=c+2^{rA}y.                                    \tag{6}
\]

For completeness, `y` is an integer: expand the repeated affine
map and multiply its numerator by the odd integer `delta`.
Modulo `2^(rA)` the result is `3^(rK)(delta*x-c)`; its odd
factor is invertible. This also proves the usual signed-prefix
criterion. Integrality of the final affine iterate enforces every
earlier branch by successive reduction modulo powers of two.

The band hypothesis gives `D<=2^(A+2)`, and (2) gives

\[
 c<2^{2A+2}\le2^{rA-1}\quad(A\ge3,\ r\ge3).            \tag{7}
\]

If `delta<0`, positivity makes `y<0`. If `delta>0`, a negative
integer `y` would contradict (6), (7); since `y!=0`, it is positive.
In either case,

\[
 x\ge\frac{2^{rA}-c}D>2^{(r-1)A-3}.                    \tag{8}
\]

The prefix of length `t<=rA` of the repeated canonical word has
exactly `ceil(tK/A)` ones. Its multiplier is at least

\[
 3^{tK/A}2^{-t}\ge2^{-2t/A}\ge2^{-2r},                  \tag{9}
\]

using `3^K>=2^(A-2)`. Its additive carry is nonnegative, so
`T^t(x)>=2^(-2r)x` throughout the old event.

For positive integers, `z/2<=T(z)<=2z`. Up to `H` forward
steps beyond the old endpoint lose at most `2^H`. Up to `H`
actual predecessor steps before the old start have values at least
`x/2^H`. The predecessors are the given orbit's values; none is
freely selected. Thus every value in the full interval satisfies

\[
 x_t>2^{(r-1)A-2r-H-3},\qquad -H\le t\le rA+H.          \tag{10}
\]

No upper bound on `y`, no divergence assumption and no future-depth
condition were used in (10).

## Excluding all contained replacements

Let `L=rA+2H` be the length of the available interval. A contained
square has `B<=L/2`. By (3), the height of its start is less than
`1440(C+1)L^14 2^(L/2)`. A contained cyclic mechanical one-copy
event has `B<=L`, so (5) gives a start below `2160(C+1)L^15`.
Both heights are therefore strictly below

\[
 U=2160(C+1)L^{15}2^{L/2}.                               \tag{11}
\]

Put `t=r-2>=1`, and recall `E=floor(A/2)-9-2H`. The difference
between the exponent in (10) and `L/2` is

\[
 (r-1)A-2r-H-3-L/2
 =t(A/2-2)-7-2H
 \ge E+15(t-1),                                        \tag{12}
\]

because `A>=36`. Also

\[
 L=(t+2)A+2H\le3t(A+H),\qquad
 t^{15}\le2^{15(t-1)}.                                 \tag{13}
\]

The second inequality follows from `t<=2^(t-1)` for positive
integers `t`. The certificate hypothesis now gives

\[
 \begin{aligned}
 2^{(r-1)A-2r-H-3-L/2}
 &\ge 2^E2^{15(t-1)}\\
 &\ge2160(C+1)[3(A+H)]^{15}t^{15}\\
 &\ge2160(C+1)L^{15}.
 \end{aligned}                                         \tag{14}
\]

Thus the lower bound (10) exceeds the upper bound (11). This
contradiction excludes every replacement specified in part (b).
In particular, no enumeration of candidate words or periods is needed
in the proof, and the repetition count `r` is unrestricted above.

Finally, if `0<=H<=A/8`, then

\[
 E\ge A/4-10,\qquad 3(A+H)\le27A/8<4A.
\]

For each fixed `C`, the exponential `2^(A/4-10)` eventually
exceeds `2160(C+1)(4A)^15`. This proves the uniform eventual
assertion. It is an effective comparison, without claiming a sharp
threshold.

## What the exclusion does not assert

The old mechanical power can still exist. The argument gives no event
inventory, no same-orbit renewal outside the stated interval, and no
floor for the old long-repetition address. If such old events recur
with growing `A` on one fixed orbit, the conclusion applies to them
with any fixed replacement bound, including one depending on that
orbit. It then rejects the proposed local renewal on that orbit;
it does not reject the existence of that orbit.
