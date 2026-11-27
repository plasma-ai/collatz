---
name: theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity
desc: "A fixed finite linear clock law on every three-letter window has only one supported phase."
tags: []
sources: []
id: L10635
statement: |
  Let a_0,...,a_r be fixed real coefficients, not all zero. Suppose
  a_0+sum_{j=1}^r a_j 2^(e_0+...+e_(j-1)) is a positive integral
  power of two for every (e_0,...,e_(r-1)) in {1,2,3}^r, where
  integral powers include negative exponents. Then exactly one a_j
  is nonzero, and it is a positive integral power of two. Consequently
  a normalized weighted-source-shift operation defined by such a law
  is a physical phase shift and cannot lower the original cycle rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10635_fixed_local_clock_rigidity/_proof|_proof]]: The three-value dyadic identity forces a fixed full-language linear clock law to have singleton support.

***

The same coefficients must work for every window in the full language.
The statement allows arbitrary signs but does not cover coefficients
selected from the whole source, restricted admissible languages, or
different charts with paid entry and exit.

## Standing and evidence

Author-recorded tier 0. The [elementary proof](_proof.md) covers every
finite support length and needs no finite enumeration. The
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/_index|supplementary exact evidence]]
checks all dyadic exponent triples in [-8,8] for the three-value lemma.
It does not supply the universal quantifier or independent review.

## Roadmap

The stated restriction is closed. The
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/scope|source-conditioned and variable-chart repairs]]
lie outside its hypotheses and remain live.
