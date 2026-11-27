---
name: theory/g0_cycles/L9060_uniform_variable_defect_exclusion
desc: "Uniform ordinary exclusion for the variable A defect before powers of B."
tags: []
sources: []
id: L9060
statement: |
  Let A=11212, B=21212, and B2=221212. Every positive-conductor
        exponent word A^r B^n with r>=1,n>=0, and every such word
        A^r B^n B2 with r,n>=0, is nonordinary. This includes all rotations
        and repeated presentations, under the qualified L328 premise.
status: proved
tier: 0
depends_on: ["L328", "L9058"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9060_uniform_variable_defect_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9060_uniform_variable_defect_exclusion/_proof|_proof]]: Uniform ordinary exclusion for the variable A defect before powers of B.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the qualified effective logarithm bound]]; [[theory/g0_cycles/L9058_repeated_block_divisor_compression/_index|L9058 supplies the complete-word determinant identity]].

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
