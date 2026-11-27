---
name: theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence
desc: |
  Exact polynomial row-filter checks and reconstructed primitive
  decimated pencils with seed valuations and multiplier/sign controls.
tags: []
sources: []
created: 2026-10-26T20:28:39Z
updated: 2026-10-26T20:39:52Z
---

# theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence

[[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|..]]

[[theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence/nonperiodic.py|nonperiodic.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence/main.py
```

The driver uses exact FLINT polynomials and rational matrices. It checks
the coefficientwise row-filter identity and order lower bound, reconstructs
the primitive pencils at n=3,6,9,12, evaluates them at independently
computed finite seed residues, and checks the full-content divisor.
Multiplier five and offset minus are tested at n=3,6. Evaluations at
bank one are kept distinct from evaluations at the compatible seed.
An independently built w recurrence checks the coefficientwise identity
with L3335's canonical mixed grid, including the sign convention.

The driver also runs [the nonperiodic transfer diagnostic](nonperiodic.py).
It uses d_j=1+ceil(j/3)+t_j, where t_j is binary digit-sum parity,
and recomputes the compatible seed from that perturbed tape. At n=9
the full multiplier-prime content is 49, below the proposed periodic
bound 85. Sampling grids (6,1,0), (6,2,1) and (12,2,1), with the
entries indexed by row_step*i+column_step*j+shift, are tested at
n=6,9. Each has a negative exact primitive margin. These are finite
counterexamples to the stated transfer and finite sampling failures,
not a proof that every adaptive supplier fails. Both controls are
retained at n=6 for the original grid.
The asymptotic theorem rests on the proof, not on the finite table.
No independent verification is claimed. Runtime is a few seconds.
