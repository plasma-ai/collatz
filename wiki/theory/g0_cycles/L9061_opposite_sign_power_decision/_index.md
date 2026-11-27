---
name: theory/g0_cycles/L9061_opposite_sign_power_decision
desc: "An effective finite decision for ordinary cycles in fixed opposite-sign two-power families."
tags: []
sources: []
id: L9061
statement: |
  Fix positive-exponent words P,Q,V, with P possibly empty,
        Q,V nonempty and D(Q)<0<D(V). Under the qualified L328 premise,
        ordinary positive members of P Q^r V^n, r,n>=0, are effectively
        decidable by a finite computation plus finitely many constant-point
        families. The latter occur exactly when P Q^r is a power, possibly
        empty, of the primitive root of V; their point is N(V)/D(V).
status: proved
tier: 0
depends_on: ["L328", "L9058"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9061_opposite_sign_power_decision

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9061_opposite_sign_power_decision/_proof|_proof]]: An effective finite decision for ordinary cycles in fixed opposite-sign two-power families.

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
