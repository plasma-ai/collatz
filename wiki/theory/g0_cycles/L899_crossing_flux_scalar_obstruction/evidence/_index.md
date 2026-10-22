---
name: theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence
desc: |
  Exact full-domain reconstruction of the crossing-scalar obstruction.
  The carry recurrence is compared with direct position sums;
  all four tables and incompatible rational bounds are checked.
tags: []
sources: []
created: 2026-10-21T00:31:17Z
updated: 2026-10-21T00:31:17Z
---

# theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence

[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_index|..]]

[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`
path from the repository root. Default and `--quick` agree.
The program uses Python integers, `Fraction` and the shared
`tools.Checker` harness; no input is fetched or output file written.
Expected runtime is below one second.

The complete inputs are `(A,K)=(24,14)`, the two specified half-word
domains, the actual three affine residue maps, and levels 13,14,16,17.
The exact expected tables are embedded in the checker and printed
in the proof. Independent direct word sums check the carry-generation
recurrence within this author computation. This is not an independent
review or an asymptotic estimate.
