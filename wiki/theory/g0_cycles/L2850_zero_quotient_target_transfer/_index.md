---
name: theory/g0_cycles/L2850_zero_quotient_target_transfer
desc: "Zero canonical arrays, pinned endpoint bounds and either one full normalized conductor do not force a half target at changed forcing."
tags: []
sources: []
id: L2850
statement: |
  Let d be a positive odd integer prime to three. Suppose an ordinary
  3x+d cycle is primitive of length 2t and total 2a, with
  3^t<2^a<4^t and nonconstant absolute half-height. Assume its values
  are coprime to d and its primitive period is least among such cycles
  other than the standard fixed point d.
  At every cut the actual value equals its full canonical itinerary
  residue. At each cut oriented with h>=0, both half quotients are zero
  and their canonical endpoints lie strictly between 0 and 2*3^t.
  Assume gcd(d,2^a-3^t)=1 or gcd(d,2^a+3^t)=1.
  Then a positive ordinary cycle word of length t and total a exists
  for the same map 3x+d.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:30:06Z
---

# theory/g0_cycles/L2850_zero_quotient_target_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2850_zero_quotient_target_transfer/_refutation|_refutation]]: Zero canonical arrays, pinned endpoint bounds and either one full normalized conductor do not force a half target at changed forcing.

***

Zero canonical arrays, pinned endpoint bounds and either one full normalized conductor do not force a half target at changed forcing.

**Standing.** Complete author-recorded refutation, tier 0.
No independent review or formal verification is claimed. The
[argument](_refutation.md) supplies the exact statement's warrant.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|The inverse-digit sketch]] explains the role and
retains the open ordinary-source-to-target implication. Its
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|exact executable evidence]] reconstructs the
witnesses, complete control cells and explicitly bounded tests.

## Roadmap

The relaxed forcing-variable assertion is refuted. The literal-unit supplier with both conductors, all-cut inverse data and the actual periodic/antiperiodic seam remains open.
