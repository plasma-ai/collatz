---
name: theory/g0_cycles/L2984_cyclic_gap_graph_phase_anchor
desc: "A finite graph classifies closed equal-total block words with integral boundary gaps while retaining the absolute ordinary phase."
tags: []
sources: []
id: L2984
statement: >-
  Fix a finite nonempty alphabet of positive odd-exponent words with common totals (a,k), 2^a>3^k, and unit affine numerators S in a set E. Put b=2^a, u=3^k, d=b-u and I=[min(E)/d,max(E)/d]. Form states (S,z), S in E and z an integer with |z|<=floor((max(E)-min(E))/d), such that x=(S-bz)/d and x+z belong to I. Join (S,z) to (T,z') when bz'=uz+T-S. Closed walks in this graph correspond exactly to closed alphabet sources with integral boundary gaps. The residue (S-bz) mod d is constant along a walk; a closed walk is an ordinary positive source if and only if this residue is zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:08Z
---

# theory/g0_cycles/L2984_cyclic_gap_graph_phase_anchor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2984_cyclic_gap_graph_phase_anchor/_proof|_proof]]: A finite graph classifies closed equal-total block words with integral boundary gaps while retaining the absolute ordinary phase.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated implication with its hypotheses. No independent review or resolution
of the full positive-cycle target is asserted.

**Conventions.** Unit shortcut rows are x/2 at even labels and (3x+1)/2 at
odd labels. Positive odd exponents e record the complete divisions between
consecutive odd labels. Every cyclic context includes its actual closing seam.
Ordinary means every label is an integer; a rational source need not be ordinary.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/_index|evidence owner]] specifies exact inputs, arithmetic, coverage and limitations.
The written argument supplies the universal deduction.

## Roadmap

The stated result has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/_index|The source-selection sketch]] explains why its full-target application remains open.
