---
name: theory/g0_cycles/L2432_short_w_return_frequency
desc: "Every common-height ordinary W cycle must have more than one short suffix per 2048 physical odd steps, even with unbounded intervening returns."
tags: []
sources: []
id: L2432
statement: |
  Let b=2^H with integer H>=1 and
  J_H={h in Z:b<=h<2b,h=3 mod4,3h+1>=4b}.
  Suppose a positive ordinary integer cycle of T(x)=oddpart(3x+1)
  meets J_H, has every state below 4b, and every literal first return
  to J_H has exponent word W(k,r)=(1,k,1^r), k>=2,r>=0.
  Let K be its primitive odd period and S the number of those returns
  with r<=23 in one primitive period. Then 2048 S>K.
  There is no upper bound imposed on k, r, or their variation.
status: proved
tier: 0
depends_on: [L2431, L2920, L2921]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:33:08Z
---

# theory/g0_cycles/L2432_short_w_return_frequency

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2432_short_w_return_frequency/_proof|_proof]]: A weighted renewal count retains both context boundaries; sliding-window selection and exact period reductions give a positive short-return frequency.

[[theory/g0_cycles/L2432_short_w_return_frequency/evidence/_index|evidence/]]: Exact weighted renewal and cyclic-window checks, four period reductions, a short continued fraction, and all remaining periods.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) encodes
every exit label in a physical window and uses the global frequency only
to select sufficiently many windows. Its [evidence](evidence/_index.md)
checks the renewal count, cyclic boundary accounting, analytic constants,
continued fractions, and every remaining period. No independent verification
is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|L2431]]
supplies the run-label constraint, the integer height estimate for all W
cycles, and exclusion when there are no short returns.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
bounds the minimum in terms of the period for the infinite range.
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's finite
continued-fraction certificate]] bounds the successor digits in the
intervening range. All these inputs retain their author standing.

The conclusion concerns the number of short returns divided by the
physical odd period, not their proportion among returns. It strengthens
the existence of a short return in the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]] to a positive frequency bound. It leaves frequent short returns
and old suffixes containing further divisions unresolved.

## Roadmap

The frequency bound has no remaining mathematical obligation at author
standing. The whole-cycle argument needs an arithmetic restriction on the
frequent-short regime, together with coverage of arbitrary old suffixes.
