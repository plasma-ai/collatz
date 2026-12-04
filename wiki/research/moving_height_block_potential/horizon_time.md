---
name: research/moving_height_block_potential/horizon_time
desc: |
  A fixed moving-height descent horizon bounds the time to first descent logarithmically, without supplying a total stopping-time constant.
tags: []
sources: []
created: 2026-10-29T08:55:00Z
updated: 2026-10-29T08:55:00Z
---

# research/moving_height_block_potential/horizon_time

***

A fixed horizon such as
[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16]]
would give logarithmic time to first descent below the original source.
It does not, by this argument, give logarithmic total time to 1.
The distinction matters when comparing a block certificate with a
conjectured total stopping constant.

For a block starting at y of height H, its odd count t<=H+1 and its
cumulative valuation A>H, unless it stops early at 1. In the latter
case descent is already achieved. Otherwise its affine form gives

    3^t y/2^A<3^(H+1),
    C_t/2^A<=(1/2)sum_(m=0)^(t-1)(3/2)^m<3^t.

The carry bound uses the fact that each remaining odd valuation is at
least one. Thus y'<2*3^(H+1), and, with L=log2(3),

    H'+1<=L(H+1)+2.

Use l=158497/100000>L, certified by 3^100000<2^158497.
Exact arithmetic gives (l^16-1)/(l-1)<2710 and 2/(l-1)<7/2.
Shifting H+1 by 2/(l-1) and summing the recurrence therefore bounds
the odd edges through sixteen blocks by

    2710(h+9/2)<12000(h+1), h>=1.

For shortcut time, at each odd edge S(n)+1<=(3/2)(n+1), so the last
pre-edge state satisfies n_pre+1<=2*3^H. The last numerator is below
2*3^(H+1), and the preceding cumulative valuation is at most H.
The block's total valuation is consequently less than (1+L)(H+1).
The same geometric sum bounds shortcut time by a constant times h+1.
Every fixed block horizon has an analogous bound with a different
constant.

Under D16 these bounds apply to the first boundary below x. Strong
induction would yield convergence, but the strict drop has no uniform
fractional size in this argument. Repeating first descents therefore
does not prove a uniform O(log x) total stopping time. No converse
from convergence to D16, or strict-strength classification, follows.

**Verification record.** Author-recorded height recurrence and rational
constants. The
[[research/moving_height_block_potential/source_carry_phase/evidence/_index|carry-moment checker]]
replays the inequalities on the retained originals and controls, with
the cumulative affine identity and original source kept throughout.
The uniform statement rests on the displayed argument, not that panel.
