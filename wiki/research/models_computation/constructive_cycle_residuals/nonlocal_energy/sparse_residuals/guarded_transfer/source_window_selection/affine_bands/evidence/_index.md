---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence
desc: "Deterministic original-source replay of affine certificates, signed-form exhaustion and zero-subtracted fibres."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T12:56:57Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/main.py|main.py]]: ...

***

This entry point checks the finite claims supporting
[[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 the literal compiler]], [[theory/models_computation/L9681_signed_pair_germ_counterexamples/_index|L9681 the two signed-pair counterexamples]]
and [[theory/models_computation/L9682_native_mass_three_barrier/_index|L9682 the sharp predivision barrier and exact fibre excess]].
For [[theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_index|L9680 the conditional eventual strip bound]] it checks only
the stated small integer comparisons and quarter-arc occupancy;
the analytic reduction and its L2921 dependency are retained in prose.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/main.py
```

The default is the full check; typical runtime is several minutes,
single threaded and below 4 GiB. `--quick` skips the full
24646-coordinate odd mass-three barrier and therefore cannot certify
that negative clause. All other checks still run. Required dependencies
are the repository environment, GMP arithmetic through gmpy2 and NumPy.

The new exact inputs `assets/minimum_germs.json` and
`assets/small_germs.json` contain complete exponent arrays and integer
anchors obtained by completing genuine integer windows with exponent
compositions of fixed total weight. The existing surrounding assets
`near_critical_word.json`, `mountain_word.json`, `local_word.json`
and `mixed_fibres/evidence/assets/complete_word.json` are resolved by
path from this evidence folder. Each source and its closure are rebuilt
from its exponent array. No saved result, digest or discovery seed
substitutes for the input or its verification.

`util/source.py` reconstructs original numerators, native quotients,
exact Sigma intervals and the minimum germs. `util/literal.py` compiles
selected smooth divisions and checks original-numerator equalities.
`util/pairs.py` exhausts all possibly subunit signed pairs using exact
value windows and equal/opposite residue buckets. `util/mass_three.py`
exhausts odd forms by a real-window or ternary-residue dichotomy;
its binary64 brackets are checked against exact rationals and rounded
outward at each operation. These brackets select only a candidate
superset. Final valuations and strict comparisons use integers.
`util/fibres.py` counts all zero multiplicities and the nonzero band
separately with exact sums and intervals.

The complete candidate filters are cross-checked against brute force
on all 305 primitive positive-conductor words over {1,2,3} of lengths
2,...,5. The controls use all four complete native cycles and terminal
repetitions 1,2,3,5; the two-fibre tests use repetitions 1,2,5 and
three native smooth moduli, giving 45 cases. They retain 167133 total
ordered zero collisions and zero nonzero-band mass. The dilute family
is checked for K=2,...,120. These finite calibrations do not establish
any unproved universal forcing estimate.

**Standing.** This is author evidence. The current full entry point
recomputes the claimed finite results; no independent examination,
formal verification or universal cycle solution is asserted.

The mismatch-transport check reconstructs the complete word
(1,1,1,2,3), its original D=13 and rho=(227,347,527,797,601).
For v=(11,1,-14,17,-15) it checks zero coefficient sum, mass 58,
height 17, v dot rho=0 and the cyclically shifted image -2/13.
It also reconstructs v from the actual recurrence rows with coefficients
(-1,-1,4,-3,1). This refutes preservation of the zero fibre across
arbitrary mismatches. Preservation along common contexts is unaffected.
The source is rational, and the finite check is neither an ordinary
cycle counterexample nor a barrier for the complete residual framework.
No independent review or stronger standing is attached to this scope.

The retained `assets/mismatch_flux.json` is a second, larger complete-source
certificate. `util/mismatch.py` rebuilds the unchanged word of length 15601
and weight 24727, checks its actual minimum, reconstructs the original
zero of mass 288 and coefficient sum six, and verifies its shifted flux.
Actual binary division and the unit row produce the recorded even vector
of mass 210, height 34 and support eighteen. Independently reconstructing
the affine form gives (65m-4665007)/509607936, strictly between zero
and 3593/1000000 on the full Sigma interval. These are exact rational
checks. The file is a witness, and its discovery algorithm is unnecessary
for replay. The certificate neither changes the mass-three obstruction
nor supplies a uniform bound on the mass needed by all complete sources.
