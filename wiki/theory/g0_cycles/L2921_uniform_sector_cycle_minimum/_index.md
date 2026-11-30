---
name: theory/g0_cycles/L2921_uniform_sector_cycle_minimum
desc: "An all-height one-sided logarithm bound and an explicit minimum bound for every hypothetical nontrivial positive integer cycle."
tags: []
sources: []
id: L2921
statement: |
  For integers n>=1 and 0<c<n/2, if
  Lambda=c log(4/3)-n log(9/8)>0, then
  Lambda>2^(-18433) n^(-14/3), with natural logarithms.
  Consequently every nontrivial positive ordinary integer cycle
  of the accelerated odd 3x+1 map, with K odd steps and minimum m,
  satisfies m<(2^18433/3) K^(17/3).
  No coprimality condition on the exponent totals is required.
status: proved
tier: 0
lean: Collatz.L2921.claim
depends_on: [L2919, L2920]
created: 2026-10-26T00:00:00Z
updated: 2026-11-30T02:56:24Z
---

# theory/g0_cycles/L2921_uniform_sector_cycle_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_proof|_proof]]: An explicit threshold-free sector bound, including unreduced fractions, and its ordinary-cycle minimum consequence.

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/evidence/_index|evidence/]]: Exact continued-fraction coverage, finite minimum descents and signed or changed-multiplier controls for the uniform sector bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines
an explicit infinite estimate with a finite continued-fraction certificate.
The [evidence](evidence/_index.md) regenerates that certificate and the
small ordinary descents used in the cycle consequence. The declaration
named in the `lean:` field, `Collatz.L2921.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays author-recorded (tier 0). No independent whole-proof
verification is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]]
supplies the bound for n at least 2^65536.
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920's
continued-fraction digit clause]] bounds every successor partial
quotient needed below that threshold; its cycle-exclusion clause is not
used. L2920 itself uses L2919, so this corollary creates no circular
dependency.

The coefficient sector and positive sign remain hypotheses of the
logarithm estimate. The cycle consequence concerns the minimum, not a
global maximum or a bound on K. The
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
sketch]] states the remaining context and height suppliers needed for the
whole cycle target.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0) proves a one-sided bound with exponent 25/6 and constant 2^(-53)]],
at the price of a published bound on primes, which this claim and L2919
do not need.

## Roadmap

The two displayed bounds have no remaining mathematical obligation at
author standing. Exclusion of arbitrary positive integer cycles remains
open.
