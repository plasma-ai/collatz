---
name: theory/g1_tower/L598_nonincreasing_bank_trio/evidence
desc: |
  Machine controls for the non-increasing-bank lead: the tail
  exclusion's control (frozen-solution enumeration, the D0 = 99
  crossover with persistence certificate, corpus scan with zero
  crash-bound violations, longest-run census) and the quantitative
  form's control (exact E-iterates, the strict-hop law, the deep-regime
  emptiness check, both essential-hypothesis mutations) — exact
  integers throughout, no floats in any verdict.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L598_nonincreasing_bank_trio/evidence

[[theory/g1_tower/L598_nonincreasing_bank_trio/_index|..]]

[[theory/g1_tower/L598_nonincreasing_bank_trio/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L598_nonincreasing_bank_trio/evidence/nbtq_control.py|nbtq_control.py]]: ...

[[theory/g1_tower/L598_nonincreasing_bank_trio/evidence/nonincreasing_bank_exclusion_control.py|nonincreasing_bank_exclusion_control.py]]: ...

***

Two controls under one entry point: main.py runs the tail exclusion's
control and the quantitative form's control at their documented
domains and is green only if both end GREEN. Every verdict is an
exact-integer comparison, and a truncated census fails loudly rather
than certifying silently.
