---
name: theory/g0_cycles/L2000_constant_height_single_reversal_exclusion
desc: "Joint source integrality and a phase lower bound exclude a single reversal per half period at every positive constant height."
tags: []
sources: []
id: L2000
statement: |
  No positive ordinary integer forcing-one 3x+1 cycle with a positive
  exponent word of length 2t, total 2a, and constant absolute half-height
  H>=1 has exactly one half-height sign reversal in a half period.
  The conclusion requires no gcd guard, least-period hypothesis, or
  height bound. It consumes L328's effective irrationality bound with
  its published-source qualification.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:35:09Z
---

# theory/g0_cycles/L2000_constant_height_single_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2000_constant_height_single_reversal_exclusion/_proof|_proof]]: A common numerator, joint Bezout divisibility, an exponential discrepancy bound, and exact enumeration below the cutoff.

***

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective lower bound for a positive logarithmic discrepancy]]
used in the [proof](_proof.md), with its stated qualification on the
published Rhin Proposition.

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|exact evidence]]
checks the analytic cutoff, the seven surviving parameter triples, and
all 27 corresponding words.

## Roadmap

The single-reversal case is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|The full-source sketch]]
retains the unbounded-reversal integrality problem.
