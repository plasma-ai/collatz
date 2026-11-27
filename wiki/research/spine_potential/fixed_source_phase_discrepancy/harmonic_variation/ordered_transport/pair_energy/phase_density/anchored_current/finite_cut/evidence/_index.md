---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence
desc: "Exact fixed-cut, shadow, block-interface and mandatory-even bank checks, with original-source controls."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/main.py

The default runs the full finite domain and typically takes a few seconds.
It needs only the repository Python environment. Required inputs are exact
integers and fractions in the helpers; reports are regenerated in the ignored
output directory. The shared Checker and explicit failure guards remain active
under Python optimization. No saved success output is consumed.

The checks cover the polynomial and complete masks at 44 and 50; original
$I_{16}$ time/weight shifts at 22,55,400,2000; complete small moving masks
including 2/41; exact terminal shadows through 2000; the variable-product
short-band algebra; finite 9/8 and 2187/2048 block interfaces; translated
all-odd families; the mandatory-even bank recurrences; and both control maps.
The finite-cut cases include 3,840 source/time identities and the induced
bank checks 8,000 endpoint/window cases. Long-prefix bank tests add 4,804
states of the same fixed sources 27 and 31. The longer identities are not
complete large companion enumerations.

Comparisons use integer polynomial coefficients, rational fourth-root brackets
or exact fourth powers of bank weights. Decimal phase summaries are diagnostic.
Finite windows, masks and changing realizers do not prove any universal bound,
infinite realization, independence tier or Lean statement.
