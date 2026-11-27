---
name: theory/g0_cycles/L9062_bounded_alternation_exclusion
desc: "Ordinary exclusion for two or three alternating clusters of the specified A and B blocks."
tags: []
sources: []
id: L9062
statement: |
  With A=11212 and B=21212, let W=product_(i=1)^m A^r_i B^n_i,
        where r_i,n_i are nonnegative integers and sum r_i>=1. For m=2 or3,
        no positive-conductor W is ordinary, under the qualified L328 premise.
        For each fixed 1<=m<=106 the same argument gives an effective finite
        ordinary decision, without asserting an empty remainder for all such m.
status: proved
tier: 0
depends_on: ["L328", "L9058", "L9061"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9062_bounded_alternation_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9062_bounded_alternation_exclusion/_proof|_proof]]: Ordinary exclusion for two or three alternating clusters of the specified A and B blocks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the qualified effective logarithm bound]]; [[theory/g0_cycles/L9058_repeated_block_divisor_compression/_index|L9058 supplies the complete-word determinant identity]]; [[theory/g0_cycles/L9061_opposite_sign_power_decision/_index|L9061 supplies an effective finite decision for ordinary cycles in fixed opposite-sign two-power families.]].

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
