---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/evidence
desc: Exact rational polynomial witnesses, residue and arithmetic controls, with separate optional producers for exploratory full-return prices.
tags: []
sources: []
created: 2026-10-28T17:43:02Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/evidence

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/evidence/produce.py|produce.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/evidence/main.py`.
Default and `--quick` run the same exact checks. The entry point uses the
standard library and shared checker, writes nothing, and retains its checks
under Python `-O`. It replays all five rational multipliers from
`assets/polynomial_trials.json`, both complete convolution norms and terminal
rows, the separated-circuit Gram lower bound, periodic controls, exact core
returns and the finite formal-word realizer. Allow about a minute and less
than 1 GiB. The nine-anchor source has its own
[[theory/g1_tower/L3751_deep_return_positive_cost/evidence/_index|exact evidence]].

For exploratory reproductions, run `produce.py --probe NAME` in this same
directory by its repository-relative path. These producers retain the
integer source, seeds, actual exponent reduction modulo a 256-bit phase
denominator, time grids, full reciprocal terms and inherited weights.
They use the installed NumPy and single-thread numerical libraries.
Larger probes need a 4 GiB memory ceiling; they run separately, ordinarily
in seconds to minutes. Outputs go only into ignored `output/`.

| probe | product and scope |
|---|---|
| `arithmetic_tests` | integer return equations, finite-bank controls, corrected finite word and periodic multipliers |
| `stencil_grams` | proposed rational polynomial coefficients, then exact complete convolution prices |
| `augmented_stencils` | overlapping circuits joined to actual mixed lags, with exact trial prices |
| `normalizer_residues` | exact off-diagonal source residue counts |
| `harmonic_weights` | finite-sample harmonic fitting and independent-sample full prices |
| `harmonic_returns` | literal inherited harmonic density, after `harmonic_weights` |
| `log_coboundaries` | full old/new and parity-selector logarithmic features |
| `transfer_overlap` | weighted root covariance and its invariant repair |
| `invariant_returns` | one recursive density through all eight fixed-source returns |
| `conditional_prices` | residue-class optimum diagnostics and exact high-modulus constant, after `invariant_returns` |
| `conditional_return_balance` | complete signed residue-vector accounting, after `invariant_returns` |

`produce.py` runs missing dependencies automatically; `--fresh` repeats
them. No saved optimizer output is mathematical evidence. Sampled dual gaps
certify only the finite training problem; validation prices and signs do
not carry a Haar error enclosure. The exact continuous results are proved
in [[theory/g1_tower/L3750_harmonic_logarithmic_corrections/_proof|L3750]].

`assets/README.md` and `util/README.md` describe the files in those
folders.
