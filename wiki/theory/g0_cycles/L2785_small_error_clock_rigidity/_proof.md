---
name: theory/g0_cycles/L2785_small_error_clock_rigidity/_proof
desc: "Dyadic separation and an elementary ordinary floor fix every small-error target clock."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2785_small_error_clock_rigidity/_proof

Every source and target exponent e,f is a positive integer.

For an erased edge put t=e+h_next-h. Eliminating x and x_next gives

\[
 (2^t-3)y/d=2^t\epsilon_{next}-3\epsilon+\alpha2^{-h}.
\]

For integer t, |2^t-3|>=1 and (2^t+3)/|2^t-3|<=7. The largest
ratio occurs at t=2; the two remaining ranges t<=1 and t>=3 follow
by monotonicity on either side of 3. Taking absolute values proves
y/d<=7B+alpha whenever y is positive.

For an emitted target edge put u=y/d, v=y_next/d, and
t=e+h_next-h-f. The two literal equations give

\[
 2^t=\frac{3(u-\epsilon)+\alpha2^{-h}}{3u+1}
       \frac{v}{v-\epsilon_{next}}.
\]

Suppose u,v>=L=3B+1. The right side is strictly below
(L+B)/(L-B)<2. It is strictly above

\[
 \frac{L-B}{L+1/3}\frac{L}{L+B}>\frac12,
\]

because

\[
 2L(L-B)-(L+1/3)(L+B)=(5B+2)/3>0.
\]

The only integral power of two strictly between 1/2 and 2 is 1. Thus
t=0 and f=e+h_next-h.

The exact finite evidence shows that each positive odd integer at most
37 reaches 1; the longest such trajectory has 41 odd steps. Therefore
every nontrivial positive ordinary cycle has minimum at least 39. For
d=1 and B<=5, the erased-edge threshold is at most 36, while the
emitted-edge threshold 3B+1 is at most 16. An ordered coupling between
nontrivial ordinary cycles can erase no edge, and every emitted edge
has the height clock. Since the target traversal is required to be one
primitive lap, its odd count equals the original source count. Summing
f=e+h_next-h around the cyclic heights gives equal dyadic counts too.

An adaptive nearest-odd construction with shifts by 2d*j, |j|<=R,
has |epsilon|<=1+2R. Hence R<=2 is covered. Multiple target laps and
primitive folding are outside the one-lap conclusion and require their
own rank accounting. Negative forcing and multiplier five are outside
the inequalities used here.
