---
name: theory/g0_cycles/L9072_unrestricted_rational_carry_supplier
desc: "The nonzero closed-carry existence assertion fails for a positive binary rational source."
tags: []
sources: []
id: L9072
statement: |
  Every primitive positive binary rational exponent source,
        cut at its actual minimum and expressed in its native reduced
        forcing delta=D/gcd(N,D), has a nonzero closed carry satisfying
        the conditions of L9069.
status: refuted
tier: 0
depends_on: ["L9069"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9072_unrestricted_rational_carry_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9072_unrestricted_rational_carry_supplier/_refutation|_refutation]]: The nonzero closed-carry existence assertion fails for a positive binary rational source.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**Dependency roles.** [[theory/g0_cycles/L9069_bounded_cyclic_carry_descent/_index|L9069 supplies a closed bounded integer carry constructs a strict same-cell target from a complete binary source.]].

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated refutation is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
