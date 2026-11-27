---
name: theory/g0_cycles/literal_compensation/L10622_retained_slope_exclusion/_proof
desc: "No positive ordinary 3x+1 cycle has exponent-to-odd-period ratio eight fifths, at any presented period."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10622_retained_slope_exclusion/_proof

***

Let z be the minimum phase of a hypothetical positive ordinary
cycle of ratio 8/5. Multiplying all its literal rows gives
2^A=product(3+1/x_i)<=(3+1/z)^K. Taking the positive K-th root
and raising to the fifth power gives

    (3z+1)^5 >= 2^8 z^5.

The ratio 3+1/z is strictly decreasing. Exact integer powers verify
the inequality at 31 and its failure at 32, so z<=31. Every odd
candidate 1,3,...,31 reaches 1 under the actual odd map; the respective
step counts are

    0,2,1,5,6,4,2,5,3,6,1,4,7,41,5,39.

The evidence entry point computes each full trajectory from scratch,
using exact valuations. A periodic orbit containing any candidate
therefore contains 1 and is the fixed odd cycle. That cycle has
exponent ratio 2, not 8/5, a contradiction.

For the retained rational source, higher-support cancellation of
186793 and closure with conductor 13 can succeed. This proof says
that final ordinary closure fails at the unchanged slope, independently
of support and height. It says nothing against changed-slope targets
or other source classes and is not a no-selector theorem for L526.
