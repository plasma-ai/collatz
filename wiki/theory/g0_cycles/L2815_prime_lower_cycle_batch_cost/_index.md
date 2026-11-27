---
name: theory/g0_cycles/L2815_prime_lower_cycle_batch_cost
desc: "The prime control has exactly seven nonconstant lower-period native cycles, all reached optimally in five signed-clock merges."
tags: []
sources: []
id: L2815
statement: |
  Put p=186793,d=13p and U_d(x)=(3x+d)/2^v_2(3x+d). Let X be its native
  positive integer cycle with primitive word (1^12,2,3,7). Every positive integer cycle of U_d with
  primitive odd period below 15 is p times a forcing-13 cycle: fixed 1
  or 13, or one of exactly seven period-five cycles with maxima
  557,653,665,761,797,905,1121. No height or exponent-total bound on the
  target is assumed. An adjacent pair-merge batch from X reaching a
  nonconstant lower-period native target needs at least five merges.
  Every such target is reachable in five signed-clock merges through a
  two-copy presentation. With nonnegative clock removals the cycles of
  normalized maxima 665/13 and 761/13 need ten merges; the others need
  five. All seven normalized conductors are exactly 13, not 1.
status: proved
tier: 0
depends_on: [L2814]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# theory/g0_cycles/L2815_prime_lower_cycle_batch_cost

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_proof|_proof]]: Minimum-coordinate reduction of all lower native periods and exact adjacent-merge costs.

***

**Standing.** Author-recorded proof with an exact complete finite reduction,
tier 0. No independent review or Lean warrant. This is a native-forcing
control, not an ordinary-cycle exclusion or a universal desubstitution bound.

**Dependency role.**
[[theory/g0_cycles/L2814_signed_clock_batch_rewrite/_index|L2814 supplies complete ordered-partition reach and positive inverse traces]].
The [proof](_proof.md) supplies the independent complete lower-period
classification and converts actual primitive periods into sharp merge costs.

The [[research/g0_cycles/nonaffine_words/cut_batches/evidence/_index|exact evidence]]
recomputes the residue window, all minimum-coordinate bounds, every short
cycle and the complete partition decisions, with explicit failure under
Python optimization. Its output is disposable, not a certificate input.

## Roadmap

The stated finite-control theorem is proved at author standing. The
[[research/g0_cycles/nonaffine_words/cut_batches/_index|ordinary selection link]]
remains open: the factor 13 in these targets is paid by the native forcing.
