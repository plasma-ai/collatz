---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence
desc: "Exact replay of local-zero witnesses, factorial clearing, native controls and the declared pair and parity-adapted selection families."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:34:23Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence/main.py
```

The default and `--quick` perform identical checks, using exact integers
and rational arithmetic. Approximate decimal output is descriptive only.
Expected runtime is several minutes; memory stays within four GiB.
The required environment is the repository Python package. No cached
output, private path or external service is an input.

## Required inputs and obligations

The source words, native maps, eighteen interleavings and offset control
are retained in
`wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/assets/sources.json`.
The exact sixteen-bin height routine is reused from `contextual_heights/`,
and affine row and graph routines from `residue_circuit_selection/`.
All inputs resolve relative to this entry point.

- `local_zero_sets.py` checks the scalar and literal seam-pair witnesses, their local classes, eight root-filter degrees and literal clearings.
- `prime_count.py` checks the conditional integer height threshold and the declared single/joint modulus counts at totals 23,14. The explicit zero witness refutes a mean-as-upper-bound argument.
- `normalized_filters.py` checks the degree-five residual denominator and all thirty-one native/cleared filter controls.
- `pair_windows.py` checks the five short candidate sets, their exact first parity mismatches, the declared same-residue pair family, and ordinary native pair norms.
- `interval_covers.py` checks open-interval covers, the transported divisor identity and its native counterexample, complete-class divisors, and the genuinely mixed members of the fixed forest bases.
- `parity_basis.py` checks every declared odd-pair path and either no adjustment or one signed even fundamental cycle, including exact native divisors, joint nonvanishing, all finite table enclosures and native controls.

Every module's mathematical assertions remain active under optimized
Python. The entry point uses the repository Checker, propagates any failed
obligation, and checks the displayed coverage and numeric enclosures
against freshly generated outputs. Outputs are disposable and written
under ignored `output/` only.

## Limits

The infinite statements are the written proofs and deductions, including
[[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_index|L2991]].
The executable checks neither prove a uniform source-selection theorem
nor exhaust all contexts, coefficients, odd supports or nonlinear minors.
They confer no independent verification tier.
