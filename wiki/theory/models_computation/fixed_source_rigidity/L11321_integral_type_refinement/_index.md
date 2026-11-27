---
name: theory/models_computation/fixed_source_rigidity/L11321_integral_type_refinement
title: "L11321: Integral type-refinement lifts"
desc: "An exact feature-lattice order controls a new class split without pricing the joint useful quotient."
tags: []
sources: []
id: "L11321"
statement: "Let g_0,...,g_(N-1) lie in Z^k, let I_1,...,I_t partition the N positions, and put m_a=sum_(j in I_a)g_j. Split one class I into nonempty I_0,I_1. Let v be the sum of the individual feature rows on I_1 and L=sum_a Z m_a. If v is outside span_Q L, refined exact contacts have equal coefficients on the two children and the kernel dimension is unchanged. Otherwise d=min{b>=1:b v in L} exists. Every refined integer contact has child-coefficient difference in dZ; if sum_a x_a m_a=d v, then d 1_(I_1)-sum_a x_a 1_(I_a) realizes difference d. Every nonzero child difference costs l1 norm at least d min(|I_0|,|I_1|)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11321: Integral type-refinement lifts

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11321_integral_type_refinement/_proof|_proof]]: An exact feature-lattice order controls a new class split without pricing the joint useful quotient.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

Let g_0,...,g_(N-1) lie in Z^k, let I_1,...,I_t partition the N positions, and put m_a=sum_(j in I_a)g_j. Split one class I into nonempty I_0,I_1. Let v be the sum of the individual feature rows on I_1 and L=sum_a Z m_a. If v is outside span_Q L, refined exact contacts have equal coefficients on the two children and the kernel dimension is unchanged. Otherwise d=min{b>=1:b v in L} exists. Every refined integer contact has child-coefficient difference in dZ; if sum_a x_a m_a=d v, then d 1_(I_1)-sum_a x_a 1_(I_a) realizes difference d. Every nonzero child difference costs l1 norm at least d min(|I_0|,|I_1|).

Read [_proof.md](_proof.md) for the complete argument.



## Roadmap

The stated result is complete at author scope. The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/_index|joint-refinement sketch]] keeps the uniform useful-height supplier and its native transfers open.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/_index|exact evidence]] retains the finite tests and their scope. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/main.py
