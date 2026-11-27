---
name: theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion
desc: "At height at least 35 a primitive ordinary repeated sum has at least eleven high letters."
tags: []
sources: []
id: L2347
statement: |
  Let a primitive nontrivial positive odd integer forcing-one 3x+1 cycle
  have original period 2t, even exponent total 2a, and constant integer
  absolute half-height H>=35.
  Write its normalized sum word beta=gamma^k with gamma primitive,
  length n, total b and h exponents greater than H. If k>=2, then h>=11.
  For k=1 one has h>=19. The repeated branch uses exact rational dual
  certificates for all nonempty reset patterns at h=4,...,10 and an
  analytic all-period tail. L328's published-source qualification and
  L2004's qualified odd reversal lower bound r>=19 remain premises.
  This is a restriction on the same original ordinary source, not an
  exclusion of all repeated sums, a new height cutoff, or a solution of
  the constant-height residual.
status: proved
tier: 0
depends_on: ["L2346", "L328", "L2004"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:57:28Z
---

# theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_proof|_proof]]: Local forcing transport, exact reset certificates, every finite fringe and the analytic tail.

***

**Significance.** Every remaining repeated sum must have at least eleven high letters. The primitive-sum conductor problem and unbounded repetition problem remain open.

**Dependency roles.** [[theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_index|L2346 supplies full-copy injectivity and the outgoing radius argument]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the power-separation estimate for the infinite tail]]; [[theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_index|L2004 supplies the qualified odd reversal lower bound]].

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) states the source domain and the limits of the conclusion. No independent verification or solution of the constant-height residual is asserted.

**How to verify.** Run from the repository root:
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|The evidence contract]] distinguishes exact certificates from finite source diagnostics and identifies every held premise.

## Roadmap

The stated result is established at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The remaining full-source sketch]] retains actual difference-conditioned sum cancellation and the unbounded repeated-sum branch as open links. [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] supplies a stronger uniform necessary count, while its two-copy exchange leaves a mixed-core arithmetic gap.
