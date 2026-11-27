---
name: theory/g0_cycles/L2922_two_run_cycle_exclusion
desc: "Every positive-defect word consisting of a run of (1,2) followed by a run of 2 has nonintegral fixed point, uniformly in both run lengths."
tags: []
sources: []
id: L2922
statement: |
  For all positive integers r,t with
  Delta=8^r 4^t-9^r 3^t>0, one has Delta>4^t-3^t.
  Consequently no positive ordinary 3x+1 odd cycle has cyclic
  exponent word (1,2)^r 2^t, or a repetition of such a word.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:16:03Z
---

# theory/g0_cycles/L2922_two_run_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2922_two_run_cycle_exclusion/_proof|_proof]]: A complete conductor divisor, an explicit logarithm tail, and a monotone finite remainder exclude the two-run class.

[[theory/g0_cycles/L2922_two_run_cycle_exclusion/evidence/_index|evidence/]]: Exact complete finite remainder and tail constants for the ordinary two-run exclusion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines
a whole-conductor divisor, a monotone reduction to one exponent per
small r, and an explicit analytic tail. Its finite remainder contains
exactly 8191 pairs. No external cycle floor, coprimality of r,t, or
independent verification is assumed.

**Dependency role.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies
the threshold-free positive sector bound]], applied with n=r,c=t.
Only its logarithm assertion is used, not its cycle-minimum consequence.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|reset and
run-quotient analysis]] explains the attempted whole-cycle application
and the surviving arbitrary-switching gap. Here E=(2); it is distinct
from the physical return D=(1,2,2) in other return constructions.

## Roadmap

The stated two-run class is excluded at author standing. Arbitrary
interleavings of these runs, and exponents outside this alphabet,
remain outside the theorem. L526 remains open.
