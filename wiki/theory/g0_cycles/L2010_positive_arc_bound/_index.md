---
name: theory/g0_cycles/L2010_positive_arc_bound
desc: "A common positive-sum divisor is bounded by any unchanged arc; signed versions require nonzero difference."
tags: []
sources: []
id: L2010
statement: |
  Let alpha and beta be different positive integer words of the same
  length t and total a. Put D=2^a-3^t and suppose D>0. Define
  rho(alpha)=sum_i 3^(t-1-i)2^(sum_(j<i)alpha_j). Let N be a positive
  odd integer prime to 3 dividing D, rho(alpha), and rho(beta). Let Rng
  be the range of their cumulative exponent differences. For any cyclic
  arc after one differing letter through the next, let L and S be its
  length and alpha-total, and let v be the complementary alpha-word.
  Then N < 2^(Rng+1)rho(v) < 2^(Rng+1)3^(t-L)2^(a-S-(t-L)).
  For two distinct signed words of the same t,a, each with odd
  reversal parity, mark the union of letter and reversal-flag changes
  to define the arcs; their positive letter words may coincide.
  The same bound holds with a common divisor of 2^a+3^t and their
  signed numerators, provided the rotated signed numerator difference
  on the chosen arc is nonzero. Signed numerators use the parity of
  reversals before each summand. Fixed reversal flags with different
  letters, or fixed letters with different reversal flags, each
  suffice for this nonzero condition.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2010_positive_arc_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2010_positive_arc_bound/_proof|_proof]]: Clear powers of two on an unchanged arc and use a nonzero ordinary numerator difference.

***

This is a restriction on specified changes between two words satisfying the
same full-conductor condition. It does not assert that every source has a
useful change or that every coupled operation is impossible.
The joint-change counterexample is retained as
[[theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_index|L2009's precise failure of the unrestricted signed version]].

**Standing.** Author-recorded, tier 0; no independent verification is asserted.

**How to verify.** Read the [proof](_proof.md) and run the
command in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|The shared exact evidence]]. Its finite tests supplement the argument and do not
certify a broader exclusion.

## Roadmap

The stated result is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming sketch]] records the remaining forcing-one
source problem and the scope of the tested repairs.
