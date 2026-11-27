---
name: theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion
desc: "Unconditional exclusion of the complete dyadic P/R/V return class by integer fold spacing, a one-sided logarithm bound and an exact finite remainder; its certificate bounds every continued-fraction digit of log_2(3) through denominator (5/2)2^327680 below 2^32."
tags: []
sources: []
id: L2920
statement: |
  Let H be a nonnegative integer, b=2^H, and
  J_H={h in Z:b<=h<2b, h=3 mod4, 3h+1>=4b}.
  There is no positive ordinary integer cycle of the accelerated
  odd 3x+1 map which meets J_H, whose odd states are all below 4b,
  and whose every literal first return to J_H has valuation word
  P=(1,2), R=(1,3,1), or V=(1,3,1,1).
  The result permits arbitrarily many of the integral folds in L2914.
  Moreover, every partial quotient of the regular continued fraction
  of log_2(3) that follows a convergent with denominator at most
  (5/2)2^327680 is less than 2^32; the largest is 698813.
status: proved
tier: 0
lean: Collatz.L2920.claim
depends_on: [L2914, L2916, L2919]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_proof|_proof]]: Full-language Legendre reduction, an explicit infinite tail and complete finite continued-fraction exclusion of the dyadic P/R/V return class.

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/_index|evidence/]]: Complete exact continued-fraction remainder, full tile-automaton tests, small-minimum descent and signed or rational controls.

[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/grammar|grammar]]: A direct three-state tile count and an unconditional upper-convergent reduction from expanded period thirty.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines
the elementary structural fold of L2914, a sharper count of the entire
decorated language, the explicit bound of L2919, and a complete exact
continued-fraction remainder. Its [evidence](evidence/_index.md)
recomputes the finite certificate. The declaration named in the
`lean:` field, `Collatz.L2920.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays author-recorded (tier 0). The result has no independent
whole-proof verification tier.

No Rhin estimate, published cycle-length floor, or unprinted effective
threshold is assumed. Only the elementary structural part of
[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914]]
and the unconditional part of
[[theory/g0_cycles/L2916_full_fold_language_consumer/_index|L2916]]
are consumed; their separately qualified alternatives are unnecessary here.

The hypotheses concern all literal returns at one common dyadic height.
The statement's continued-fraction digit clause is proved by the finite
certificate alone, independently of these return hypotheses; it supplies
the small range of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-height sector bound]]. The theorem does not assert that an arbitrary
positive integer cycle has those returns. The
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]] retains other W returns and arbitrary old suffixes outside this
class. That coverage gap, and therefore L526, remains open.

## Roadmap

The displayed restricted exclusion and its continued-fraction digit clause
have no remaining mathematical obligation at author standing. The next
whole-target step must address the omitted literal return words or the
full descent-state graph; it cannot replace them by a finite census of
the excluded class.
