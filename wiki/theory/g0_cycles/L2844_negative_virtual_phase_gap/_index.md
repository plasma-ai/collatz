---
name: theory/g0_cycles/L2844_negative_virtual_phase_gap
desc: "A nearest virtual unit lattice point can have negative phase strictly between minus one and zero."
tags: []
sources: []
id: L2844
statement: |
  In the domain of L2842, additionally suppose ef is primitive,
  the absolute half-height profile is nonconstant and
  |2x-S|<2^(a+h+1), so x is the unique nearest representative of
  its half input class to S/2. Then a negative phase xi satisfies
  xi<=-1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T17:56:04Z
---

# theory/g0_cycles/L2844_negative_virtual_phase_gap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2844_negative_virtual_phase_gap/_refutation|_refutation]]: A nearest virtual unit lattice point can have negative phase strictly between minus one and zero.

***

This refutes the proposed negative-side separation even for the selected nearest residue. It does not weaken the positive-side theorem or refute L2831.

**Standing.** Complete author-recorded refutation, tier 0.
The [argument](_refutation.md) gives its exact scope. No independent review or
formal verification is claimed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-residue sketch]] identifies its role and the remaining
ordinary-source gap; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/_index|exact evidence]] checks the
witnesses and declared finite domains, not that open implication.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py
```

## Roadmap

No mathematical obligation remains for this refutation of negative virtual
phase separation. Its witness is not a positive ordinary source. The
positive-source exclusion and half-target construction in the linked
canonical-residue sketch remain open; the nearest-residue restriction
does not discharge either obligation.
