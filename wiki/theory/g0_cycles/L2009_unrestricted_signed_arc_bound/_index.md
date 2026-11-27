---
name: theory/g0_cycles/L2009_unrestricted_signed_arc_bound
desc: "Joint changes of letters and reversal positions refute an unrestricted signed-numerator arc bound."
tags: []
sources: []
id: L2009
statement: |
  Proposed assertion: let H>=1 and let (alpha,R), (beta,R') be distinct
  positive words with the same length t and total a, 2^a>3^t, and odd
  reversal sets supported on letters greater than H. Write rho_s for
  the signed numerator defined using the parity before each letter.
  Let N be any positive odd integer prime to 3 dividing 2^a+3^t and
  both signed numerators. Let Rng be the range of cumulative differences
  sum_(j<i)(beta_j-alpha_j). Mark positions where either the letter or
  reversal flag differs. For every cyclic arc after one marked position
  through the next, of length L and alpha-total S, the bound
  N < 2^(Rng+1) 3^(t-L) 2^(a-S-(t-L)) holds.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2009_unrestricted_signed_arc_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_refutation|_refutation]]: An explicit admissible pair has common signed divisor 423367 and claimed upper bound 288.

***

The proposed inequality silently requires a nonzero rotated signed-numerator
difference. Changing the letters and reversal positions together can cancel
that difference exactly. The counterexample refutes the stated arbitrary
common-divisor bound; its divisor is not the forcing-one residual conductor.
It does not refute the scoped positive integer cycle-exclusion target.

**Standing.** Author-recorded, tier 0; no independent verification is asserted.

**How to verify.** Read the [refutation](_refutation.md) and run the
command in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|The shared exact evidence]]. Its finite tests supplement the argument and do not
certify a broader exclusion.

## Roadmap

The stated refutation is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming sketch]] records the remaining forcing-one
source problem and the scope of the tested repairs.
