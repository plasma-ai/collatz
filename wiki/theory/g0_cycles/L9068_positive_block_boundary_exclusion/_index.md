---
name: theory/g0_cycles/L9068_positive_block_boundary_exclusion
desc: "A finite integer boundary cap excludes every mixture of two specified positive blocks."
tags: []
sources: []
id: L9068
statement: |
  Put S1=112,S2=1122,S4=112222,
        U=S1 S1 S2 S4^4 and V=S1 S2 S1 S4^4. No nontrivial positive
        ordinary source is a cyclic concatenation of U and V.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9068_positive_block_boundary_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9068_positive_block_boundary_exclusion/_proof|_proof]]: A finite integer boundary cap excludes every mixture of two specified positive blocks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
