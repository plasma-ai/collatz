---
name: theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction
desc: "A complete nonbinary rational cell has no lower primitive excess, block, or minimum rank."
tags: []
sources: []
id: L9065
statement: |
  The primitive word w=111111324 has (K,A,N,D,G)=(9,15,22115,13085,5)
        and primitive rank (A-K,b,min x)=(6,3,4423/2617). Among every
        positive-exponent target t of length9 and total15 with 5|N(t),
        none has smaller lexicographic primitive rank. This permits target
        denominator dividing2617 and shorter primitive roots. Thus the
        universal rational same-cell rank supplier is false even with
        equal-block minimum descent permitted.
status: proved
tier: 0
depends_on: ["L9064"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction/_proof|_proof]]: A complete nonbinary rational cell has no lower primitive excess, block, or minimum rank.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**Dependency roles.** [[theory/g0_cycles/L9064_complete_source_minimum_interval/_index|L9064 supplies a complete finite minimum interval enumerates all same-cell targets whose numerator contains a fixed full gcd.]].

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
