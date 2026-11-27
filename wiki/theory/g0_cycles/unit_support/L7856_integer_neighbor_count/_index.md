---
name: theory/g0_cycles/unit_support/L7856_integer_neighbor_count
desc: |
  An elementary Pell argument bounds positive integer neighbors in a preselected prime support, with a sharper literal-row bound.
tags: []
sources: []
id: L7856
statement: |
  Let S be a finite set of s rational primes containing 2, and let X_S consist of the positive integers t for which every prime divisor of t(t+1) lies in S.
  Then |X_S| <= 2*3^(s-1)-2^(s-1).
  For any fixed odd prime p in S, each of the subsets t=p*n with p not dividing n and t+1=p*n with p not dividing n has cardinality at most 2*3^(s-2).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7856_integer_neighbor_count

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/_index|evidence/]]: Exact integer counts, source-only product lattices, literal completions, template exceptions and final bounded-arity closure checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed.

This is a self-contained form of the classical Størmer argument, with no novelty claim. It concerns integer neighbors, not every rational or algebraic unit-equation solution. No general S-unit bound or primitive-divisor theorem is used.

The map labels the positive exponents in $4t(t+1)$ by their parity, retaining a positive even exponent as $2$. The corresponding Pell solution is the least positive unit for its labeled radicand. Different parameters therefore have different labels.

For a possible positive ordinary cycle, fix $S$ from its literal pairs before generating anything. The number of eligible rows $3n+1=2^e y$, with $n$ positive odd and $3\nmid n$, is at most $2\cdot3^{s-2}$. The same counting statement applies to the negative-offset orientation and to prime multiplier $5$; it is not a sign separator.

## Roadmap

The count supplies the integer counting consumer in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|the source-conditioned generation sketch]]. Forcing a nontrivial positive ordinary cycle to exceed it remains open. No claim about the unrederived general algebraic S-unit theorem follows.

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
