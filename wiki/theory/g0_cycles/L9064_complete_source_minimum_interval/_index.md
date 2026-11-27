---
name: theory/g0_cycles/L9064_complete_source_minimum_interval
desc: "A complete finite minimum interval enumerates all same-cell targets whose numerator contains a fixed full gcd."
tags: []
sources: []
id: L9064
statement: |
  Fix K,A with D=2^A-3^K>0 and a positive divisor G of D; put
        delta=D/G. Every positive-exponent word t with these totals and
        G|N(t) is represented, up to rotation, by a positive odd integer
        cycle of 3z+delta whose minimum is at most
        B=floor((delta*K*2^A-1)/(3D)). Enumerating odd seeds through B,
        exactly K shortcut steps and total A, retaining closure and no
        smaller intermediate state, is exhaustive, including repeated
        presentations. The target has gcd(N(t),D)=G exactly when its
        native minimum z is coprime to delta.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9064_complete_source_minimum_interval

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9064_complete_source_minimum_interval/_proof|_proof]]: A complete finite minimum interval enumerates all same-cell targets whose numerator contains a fixed full gcd.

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
