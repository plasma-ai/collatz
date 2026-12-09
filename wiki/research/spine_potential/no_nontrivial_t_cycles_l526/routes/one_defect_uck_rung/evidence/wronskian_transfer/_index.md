---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer
desc: |
  Exact transfer, depth, conductor and CRT checks; rational constants
  for the uniform m >= 92 closure; negative-sign cycle controls; and
  a cover table with one row per cyclic word in the stated union of
  bounded domains. Inputs and expected counts are retained in assets.
tags: []
sources: []
created: 2026-09-07T11:01:37Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/wronskian_transfer/main.py` (or `--quick` for the smaller core). Exact parameters and canonical-domain counts are pinned in
`assets/cover_spec.json`; the checker regenerates every row and fails on
a mismatch. Full mode uses K <= 16 and quick mode K <= 12, both under
the proved tail cap, together with the same explicit circuit parameter
box. Overlap and the two m=2 descriptions are removed. A separate check
compares canonical keys with literal word rotations.

The checker tests the Wronskian identities, nonvanishing and valuation,
Theorems A and B, initial block depth, the rational constants and
conductor estimates in the uniform closure, and the exact CRT class and
signed interval predicate. At the two closure cutoffs, it pins
`256 - 2L(256) = 12` and `512 - 3L(512) = 104` exactly and separately
checks the derivative bounds used beyond the cutoffs. An insufficient
repetition threshold or a wider width estimate fails the closure
certificate's negative controls.
The negative-sign 17-cycle supplies a genuine hit on which the transfer
and every necessary residue predicate must hold. Its first positive cell
is m=3, so its m=2 hit also checks that Theorem B cannot be extended to
negative cells.

All arithmetic is exact, using Python integers and fractions with
`tools.Checker`. A failed mathematical check or domain pin exits nonzero,
also under `python3 -O`. The probe takes several seconds and writes only
ignored `output/cover_table.json`. That output is disposable, never an
input. Proofs are in [the transfer sketch](../../wronskian_transfer.md)
and [the uniform closure](../../uniform_closure.md); finite samples do
not prove their universal conclusions.
