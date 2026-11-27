---
name: research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence
desc: "Exact replay of quadratic certificates, complete coefficient decisions, native controls and limited failed constructions."
tags: []
sources: []
created: 2026-10-29T11:34:01Z
updated: 2026-10-29T11:38:38Z
---

# research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence

[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/main.py
```

The same full finite domains run with `--quick`. Expected runtime is within
two minutes, with memory below four GiB. The driver uses `tools.Checker`;
the helpers use explicit exception guards that remain active under `python -O`.
Neither a cached output nor a guard count is a mathematical premise.

`assets/sources.json` freezes the five actual source words, multiplier and
forcing, drawn from the retained closed-source data. `assets/controls.json`
freezes all 31 native or literally cleared ordinary words, preserving signs
and native multipliers. `assets/compact_certificates.json` holds two exact
certificate inputs: phases, weights, full local classes, real intervals,
raw coefficients, fixed divisors and clearing values. Every certificate is
reconstructed before comparison. These are witnesses, not success logs.

The thirteen sequential replay legs cover:

- Every odd and shortcut pair, exact native valuations and the structural
  cancellation counterexample; the local mixed phase family and every pair
  of actual even phases with the fixed strongest odd pair.
- Complete native coefficient enumeration under L12280's analytic bound,
  ordinary controls, and 70000 synthetic implementation comparisons.
- The two offset carry counterexamples, the complete stated small offset
  census, the local-zero witness, exact Fourier histograms and block maps.
- The declared 64-value three-square pool, paid whole-class replays, and
  literal degree-two denominator clearings of all five rational sources.
- Fixed-precision positive cone decisions, 2500 floor-sum and 1000 cone
  comparisons against direct exact evaluation, and all 31 ordinary controls.
- Explicit large-precision witnesses from L12278, their full coefficient,
  modulus and context charges, the content relation with index 19, large
  ordinary local paths, and the compact two-gap certificates.

Outputs, including detailed exact witnesses and diagnostics, are regenerated
under ignored `output/`. The proofs are on
[[theory/g0_cycles/L12278_positive_quadratic_native_selection/_index|L12278's positive selection criterion]],
[[theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_index|L12279's fixed-total equivalence]]
and [[theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound/_index|L12280's native-coefficient bound]].
All floating logarithms and Fourier magnitudes are displays or diagnostics;
every acceptance comparison is exact. The evidence is author-recorded and
does not establish uniform selection, an independent tier, or L526.
