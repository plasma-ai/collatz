---
name: theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction
desc: |
  A nonunit cleared offset gives a local congruence obstruction to every source-only integer signed-product completion.
tags: []
sources: []
id: L7859
statement: |
  Let q,m,a_1,...,a_k be positive integers with q>1, let p be a prime divisor of q, and let r_i=(m*a_i+q)/(m*a_i) be finitely many positive rational ratios with p not dividing m*a_i. For every h in Z^k with r=product r_i^h_i not equal to 1, one has v_p(1/(r-1)) <= -v_p(q). Hence no such signed product produces an integer unit-pair parameter.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed.

The obstruction retains the difference between unit offset and denominator clearing for arbitrary integer product length. It applies to the rational unit word $(1,1,1,4)$ and its offset-$47$ clearing.

## Roadmap

The proof isolates a necessary integrality condition for [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|signed-product generation]]. It neither forbids generation from ordinary unit sources nor gives the missing positive-cycle growth theorem. Rational division saturation and seed enlargement require separate checks.

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
