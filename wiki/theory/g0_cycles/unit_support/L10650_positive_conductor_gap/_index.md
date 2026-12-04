---
name: theory/g0_cycles/unit_support/L10650_positive_conductor_gap
desc: |
  A uniform gap between powers of two and three rules out paid nonidentity adjacent swaps of positive ordinary unit-3 periodic words.
tags: []
sources: []
id: L10650
statement: |
  For integers k>=2 and A with 2^A>3^k,
  2^A-3^k>2^(A-k). Consequently, if w is a word of positive exponents
  of length k whose accelerated 3x+1 periodic tuple consists of positive
  odd integers, no interchange of two unequal cyclically adjacent
  exponents has an ordinary positive periodic tuple. The external premise
  is Matveev (2000), Theorem 2.1; the remaining reduction is exact.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# theory/g0_cycles/unit_support/L10650_positive_conductor_gap

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10650_positive_conductor_gap/_proof|_proof]]: A uniform gap between powers of two and three rules out paid nonidentity adjacent swaps of positive ordinary unit-3 periodic words.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
all hypotheses. No independent examination or whole-cycle exclusion is claimed.
The finite witnesses and computational reductions are rebuilt by [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the exact junction evidence]].

## Roadmap

This rules out a single-inversion ordinary descent. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|exact block payment criterion]] is a tested
repair outside that obstruction, with its source selector still missing.
