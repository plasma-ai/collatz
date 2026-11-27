---
name: theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence
desc: "Exact carry-table realization, rational linear algebra, and signed, forcing and multiplier controls for the declared boundary laws."
tags: []
sources: []
created: 2026-10-24T20:57:23Z
updated: 2026-10-24T20:57:23Z
---

# theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence

[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_index|..]]

[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/main.py
```

The default and `--quick` have identical coverage. Arithmetic is integer and
exact rational arithmetic, using the installed SymPy package and the repository
`Checker`. Runtime is normally a few seconds; memory is well below 2 GiB. No
network, private input, generated success log, or Lean result is consumed. The
checker writes no files. All exact inputs are the tile definition, constructive
realization and fixed cycle seeds in `main.py`.

The checks enumerate all 72 labelled tiles and realize every tile at column two
of a positive integer transition. They build the 72 by 24 equation matrix and
check its complete nullspace against the declared constant basis at weights
one and six. The all-positive-real-weight classification is proved in
[_proof.md](../_proof.md), not inferred from these two matrices.

The controls replay the primitive shortcut cycles for `3x+1` through
`1,-1,-5,-17`, `3x-1` through `5,17`, `5x+1` through `13,17`, and
`3x+5` through `187,347`. Both latter cycles have length 27 and weight 17.
Each step is checked with its actual parity, signed carry equation, literal
units carry, and terminal boundary. Their division by five is additionally
replayed as rational `3x+1` cycles through `187/5,347/5`, using exact residues
through eight base-six columns. These are finite controls, not a cycle census
or a proof about every rational expansion.

Boundary cancellation is tested on every basis law at both matrix weights on
the integer controls whose alphabets match the theorem and on the two rational
controls. The larger-forcing and multiplier-five controls have their stated
extended carry alphabets checked separately. They are not silently identified
with the theorem's literal table. All failures return a nonzero exit even under
Python optimization. This is author evidence, not independent verification.
