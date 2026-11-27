---
name: theory/g1_tower/L3335_three_phase_mixed_grid_supplier/evidence
desc: |
  Exact primitive pencils, compatible-bank valuations, q-difference identities, and multiplier and sign controls.
tags: []
sources: []
created: 2026-10-26T12:00:00Z
updated: 2026-10-26T11:26:24Z
---

# theory/g1_tower/L3335_three_phase_mixed_grid_supplier/evidence

[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|..]]

[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L3335_three_phase_mixed_grid_supplier/evidence/main.py
```

The driver uses exact FLINT rational matrices and integer polynomials,
and the shared Checker. It reconstructs full coefficient gcds and
independently evaluates primitive polynomials at a compatible dyadic
residue with enough retained terms. The default checks n=3,6,9,12,15,18
at (a,d,eta)=(3,1,1), and n=3,6,9,12 at (3,2,1), (3,1,-1), and
(5,1,1). It also checks the formal column recurrence and q-order
inequality for d=1,2 and 1<=l<=4 at the stated safe indices in the
driver, plus the phase identities.

The run normally takes less than a minute. There are no external input files
or retained success logs. The finite checks support the formulas; the
all-order argument is the proof page, and has author standing only.
