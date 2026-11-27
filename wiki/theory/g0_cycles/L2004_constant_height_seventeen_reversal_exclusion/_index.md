---
name: theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion
desc: "The full phase bound excludes constant-height positive integer cycles with H at least 35 and at most seventeen reversals per half period."
tags: []
sources: []
id: L2004
statement: |
  There is no positive integer forcing-one 3x+1 cycle with a positive
  exponent word of length 2t, total 2a, constant absolute half-height
  H>=35, and an odd number r<=17 of half-height sign reversals in a
  half period. No gcd guard or least-period assumption is required.
  The proof consumes the all-denominator irrationality bound
  |log2(3)-p/q|>1/(360 q^(143/10)) from L328, with its published-source
  qualification, and exact rational finite checks below t=2^21.
status: proved
tier: 0
depends_on: [L2003, L328]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:51:32Z
---

# theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_proof|_proof]]: The phase-bound consumer: an analytic all-tail cutoff and exact finite exhaustion.

***

The [proof](_proof.md) separates an analytic bound for the entire infinite
tail from a rational-interval check of every remaining period.

**Dependency roles.**
[[theory/g0_cycles/L2003_constant_height_phase_bounds/_index|L2003 gives the full phase inequalities used to bound the reversal count]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 gives the explicit irrationality measure used to bound the tail]];
its proof from Rhin's published Proposition is consumed with the provenance
qualification on that card. Rhin's underlying proof is not reconstructed here.

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|exact evidence]]
checks all 2,097,151 finite periods with integers and rational intervals.
No floating-point filter is a premise.

## Roadmap

The stated finite-reversal exclusion is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|The remaining sketch]]
still has unbounded reversal count. The strengthened bounds alone do not
exclude that range, as its retained rational controls demonstrate.
