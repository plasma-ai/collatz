---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence
desc: |
  Portable exact reconstruction of complete-row identities, canonical phases and saturated polynomial witnesses.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:56:03Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/main.py
```

The full domain is declared in [main.py](main.py); there is no quick mode.
The existing python-flint and tools packages suffice. Expected runtime is
under five minutes with at most four GiB. The checks remain active under
`python -O`. All tables are recomputed; diagnostics go only to ignored
`output/`. Neither a cached output nor a successful exit supplies independent
verification or an asymptotic theorem.

Required new inputs are [parameters.json](assets/parameters.json), the exact
finite orders and expected mathematical results, and
[polynomial_vectors.json](assets/polynomial_vectors.json), the complete
integer coefficient bases at the selected supports. The latter contains
integers indexed by their polynomial column and exponent, not success flags.
Each system, full saturation and retained vector is reconstructed before
source images are used. Unimodular transforms, complete denominator
clearing, whole gcds, exact source identities and both endpoint residuals
are checked. Positive gain certificates use integer bit lengths.

The checker also consumes the existing
[alternating-gap fixture](../../native_profiles/evidence/assets/alternating_gaps.json),
[profile-twin rows](../../pade_flags/evidence/assets/profile_twin.json),
and the homogeneous guard vectors at
`wiki/theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/assets/homogeneous_guards.json`.
The complete82-row nonlinear source is reconstructed from
`d_i=16+i+floor(sqrt i)`, carry one and unit gaps, fixing the same positive
ordinary source before all orders. All other named seeds and the rational
spike algorithm are exact inputs in the retained code. No scratch path or
private source is required.

Mathematical owners are
[[theory/g1_tower/L11706_complete_window_bank_budget/_index|the bank budget]],
[[theory/g1_tower/L11707_clean_index_source_barrier/_index|the clean-index barrier]],
[[theory/g1_tower/L11708_literal_polynomial_source_forms/_index|the polynomial construction]],
and the complete arguments in
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/epoch_banks|epoch banks]] and
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase|coefficient phase]].
The bank theorem's ineffective constant and all infinite implications
are proved or left open in prose, not inferred from finite computations.
The source-seven twin is not native H1 data. No control cycle is excluded.
