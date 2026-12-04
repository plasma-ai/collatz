---
name: theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals
desc: |
  Reduced positive return fractions give automatic square ideals, while their normalized norm elements are integral exactly at denominator one.
tags: []
sources: []
id: L10647
statement: |
  Let c,d be coprime positive odd integers with 3 not dividing cd.
  Write 3c(3c+d)=s^2 Delta with Delta squarefree, and set
  F=Q(sqrt(Delta)), gamma=6c+d+2s sqrt(Delta).
  Every prime p dividing d splits in F, and in its full integer ring
  (gamma)=a^2 for an integral ideal a of norm d. The ideal class of a
  has order dividing two. Moreover gamma/d is an algebraic integer
  if and only if d=1. Principality of a alone does not imply d=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals/_proof|_proof]]: Reduced positive return fractions give automatic square ideals, while their normalized norm elements are integral exactly at denominator one.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
all hypotheses. No independent examination or whole-cycle exclusion is claimed.
The finite witnesses and computational reductions are rebuilt by [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the exact junction evidence]].

## Roadmap

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|norm-ideal extraction attempt]]
requires a genuinely stronger simultaneous invariant: square-ideal
formation and even individual principality do not supply it.
