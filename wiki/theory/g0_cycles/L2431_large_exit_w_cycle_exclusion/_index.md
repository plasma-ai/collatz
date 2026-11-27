---
name: theory/g0_cycles/L2431_large_exit_w_cycle_exclusion
desc: "Literal W(k,r) cycles with every r at least twenty-four, and hence those with every k at least seventeen, are excluded by complete physical-word counting and integer height bounds."
tags: []
sources: []
id: L2431
statement: |
  Let b=2^H with integer H>=1 and
  J_H={h in Z:b<=h<2b,h=3 mod4,3h+1>=4b}.
  There is no positive ordinary integer cycle of the accelerated odd
  Collatz map S(x)=oddpart(3x+1) which meets J_H, has every state
  below 4b, and whose every literal first return to J_H has exponent
  word W(k,r)=(1,k,1^r) with k>=2 and r>=24.
  In particular there is no such cycle whose every return has k>=17,
  even without an explicit lower bound on r.
  Both k and r may vary without an upper bound.
status: proved
tier: 0
depends_on: [L2915, L2920, L2921]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:33:08Z
---

# theory/g0_cycles/L2431_large_exit_w_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_proof|_proof]]: Sparse exits encode their own large labels through run lengths; ordinary spacing and explicit height comparisons exclude every period.

[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/evidence/_index|evidence/]]: Exact run-language constants, a certified short continued fraction, every small period, and literal path and comparison-map controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) counts
complete physical exponent words, including the last exit label in a window.
Its [evidence](evidence/_index.md) checks the exact infinite-range constants,
a short continued-fraction certificate, all remaining periods and literal
controls. No independent verification is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915's
literal W coordinates]] constrain an exit label to at most two choices once
its following run length is known.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-cycle minimum bound]] closes the infinite tail.
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's finite
continued-fraction certificate]] supplies the uniform successor-digit bound
in the intervening finite range; its P/R/V exclusion is not used.
These premises retain their author standing.

This supplies an exclusion with unbounded return depth in the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]]. A whole W cycle must contain a suffix with r<=23 and an exit
with k<=16. Arbitrary
mixtures of shorter and longer returns, and old suffixes with further
divisions, remain outside this exclusion. A weighted extension in
[[theory/g0_cycles/L2432_short_w_return_frequency/_index|L2432]] proves
that every whole W cycle must have more than K/2048 suffixes with r<=23,
where K is its physical odd period.

## Roadmap

The stated restricted exclusion has no remaining mathematical obligation
at author standing. The whole cycle target still needs control of the
frequent-short regime and coverage of arbitrary old suffixes.
