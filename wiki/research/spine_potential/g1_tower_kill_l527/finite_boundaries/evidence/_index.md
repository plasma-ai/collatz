---
name: research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence
desc: Exact finite witnesses and arithmetic checks for binary drift barriers and canonical record transport.
tags: []
sources: []
created: 2026-10-26T16:41:22Z
updated: 2026-10-26T16:47:02Z
---

# research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence

[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/main.py|main.py]]: ...

***

This evidence checks the exact finite instances supporting L3169 and
L3580–L3582 and the adjacent failed repairs. The all-width and all-parameter
statements rest on the written proofs, with the published fixed-dimensional
Evertse premises where specified.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/main.py
```

The computation is single-threaded Python integer and rational arithmetic,
with no solver dependency. Expected runtime is under one minute on an ordinary
workstation. Floating logarithms occur only in explicitly exploratory displays
of truncated nonlinear potentials; the asymptotic signs are proved separately.
The main program uses the shared Checker, propagates every helper failure, and
writes optional recomputable reports only under ignored `output/`.

## Exact inputs and coverage

The only retained external input to the checks is `assets/finite_duals.json`.
It contains five exact rational LP dual witnesses at (width, cutoff)
(1,2), (2,3), (3,4), (4,4), (4,8). They were obtained by floating linear-program
search and rational reconstruction, then checked directly against actual
integer shortcut steps. The checker needs no discovery solver. Each witness
has positive rational weights summing to one, nonnegative count slack, and
exactly vanishing low/top endpoint coordinates. The lower bounds are one in
the first four cases and 13543/13861 in the last. These finite duals concern
nonnegative pattern weights; the signed all-width theorem has its own proof.

- `binary_boundary_families.py` checks those duals, both prefix-maximum signs,
  complete odd runs followed by one even reset, periodic unit-block frequencies
  for powers 1 through 8, and positive cycles of 3x+1, 3x-1 and 5x+1.
- `resonance_drift_test.py` checks both exact reset families and finite-offset
  scores within its declared exponent ranges.
- `priced_resonance_test.py` optimizes over every positive odd offset for each
  tested exponent, with exponent cutoffs stated in each output row. It checks
  pole witnesses, both reset signs and constant-depth chains. A truncated
  maximum is never an all-exponent upper bound.
- `nonlinear_resonance_test.py` checks the two-scale families at N=217,433,649
  and the interior-gap chains at N=2581,5011. Bank identities and asymptotic
  coefficient signs are exact; displayed finite potential changes are exploratory.
- `resonance_transport_test.py` checks raw and canonical matching at kappa=1/2,
  a<=20 on the first families and a<=12 on the interior-gap chain, including
  lost and nonpositive offsets, signed cycles, and eight composed seed-seven
  prefixes. Every quality comparison is an exact rational exponential.
- `canonical_window_test.py` checks the window identity and its inverse on
  eight prefixes of seeds 7,13,27,31,63,127, local a=0,...,8 and k=1,...,17,
  centered residues, and the fixed-offset logarithmic-price counterexample
  through precision 256 using modular exponentiation.
- `binary_lookahead_test.py` certifies global positive-penalty minima for 45
  cases with kappa=1/2,1,2; p=5,9,17,33,65; r=8,20,80. The penalty itself
  certifies the finite cutoff. It checks actual deep steps, cyclic controls,
  and the elementary block lower bound for p=3,5,7,9; r=2,3,5,8; a=0,...,99.
- `unpriced_lookahead_test.py` checks the expanded S-unit identity and its
  projective ternary readout for r=2,3,4,6; p=3,5,9,17,33,65; h=1,...,200,
  including the small-period exception M=9,h=2. This finite scan supplies
  neither an unpenalized global minimum nor an effective eventual threshold.

No test constructs an infinite positive-integer H1 orbit, supplies the missing
cofinal canonical quality, or confers independent verification standing.
