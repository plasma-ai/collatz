---
name: theory/g0_cycles/L13046_three_run_paired_exclusion
desc: "Conditional ordinary exclusion for the three-run word (22)^p(122)^(2s)(1122)^r."
tags: []
sources: []
id: L13046
statement: |
  Assume the effective measure of L328 and the ordinary finite-period
  exclusion of L12550, at their retained standing. For all integers
  p,s,r>=1, the exponent word (22)^p(122)^(2s)(1122)^r is not the word
  of a positive ordinary 3x+1 odd cycle. If such a cycle had K=2p+6s+4r
  odd phases and minimum x, block integrality would give
  K<3 log2(x)+12, whereas L328 gives x<8192 K^14.
  These contradict K>=8192 from L12550. This excludes only the stated
  three-run class, not arbitrary paired words or L526.
status: proved
tier: 0
depends_on: [L328, L12550]
created: 2026-10-29T23:54:08Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L13046_three_run_paired_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13046_three_run_paired_exclusion/_proof|_proof]]: Block divisibility gives exponential growth, incompatible with the retained polynomial height bound.

***

**Standing.** Conditional author argument, tier 0; no independent review.
The [proof](_proof.md) consumes the exact premises below and does not
reverify or strengthen either one.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328
supplies the effective irrationality measure]], retaining its published
Rhin input; [[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550
supplies the author-recorded ordinary period floor of 8192]].

The [[research/g0_cycles/source_context_carries/joint_profiles/three_runs|three-run
residual calculation]] explains the necessary divisor and why this thin
family does not cover the paired-source supplier. Its finite calibration
is rerunnable in the [shared evidence](../../../research/g0_cycles/source_context_carries/joint_profiles/evidence/_index.md).

## Roadmap

The stated conditional implication is complete. Arbitrary paired words
need a different structural bound; no such reduction is supplied here.
