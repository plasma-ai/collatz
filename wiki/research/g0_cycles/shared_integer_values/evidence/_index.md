---
name: research/g0_cycles/shared_integer_values/evidence
desc: >-
  Exact finite residue-selection grids, literal zero rectangles, transported relations and integer controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/evidence

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/evidence/main.py|main.py]]: ...

***

The entry point main.py checks the finite assertions in
[[research/g0_cycles/shared_integer_values/arithmetic_selection|the arithmetic-selection
argument]]. Its local helpers use integer and rational arithmetic. The
literal offset-17 cycle, selected-grid witness values and ten-edge circuit
are in assets/witnesses.json. All selected-grid minima are recomputed;
the stored values are comparison targets, not accepted cached success.

The only cross-owner input is the exact word and offset-five control in
`wiki/theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json`.
The center is reconstructed and every row is checked. The three grids
contain 416 moduli each, with respectively 100, 4950 and 34220 distinct
subset sums. The incidence sweep checks every pair 2^s3^t<=6 Delta with
s>=1 and t>=0. The primitive-division helper is a sufficient finite test,
not a complete integer-saturation algorithm. Internal invariant guards
are explicit exceptions, active under Python optimization.

Run `uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/evidence/main.py`.
The full run takes seconds to a minute and uses below 512 MiB. No output
files are written. Passing these finite checks does not prove a uniform
nonintegrality theorem or integer-preserving compression.

`assets/README.md` and `util/README.md` describe the files in those
folders.
