---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence
desc: |
  Re-runnable exact center payments, terminal carry and spectral counterexamples, native band and prefix-transfer tests, and control replay.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T14:18:50Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|..]]

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The full entry point regenerates reveal-center fields on complete cores
h12,14 and terminal-center fields on h12,16. It checks exact source
membership, both first families, every original-source carry identity,
integer adjacency, conservation, smoothing monotonicity, and all
reported rational bounds. The h16 centered spectral comparison includes
outward capacity errors before refuting the stated isotropic coefficient.

It also certifies all nonempty actual-label Walsh coefficients at
h12,14,16, using an exact integer full transform on every label, including
small labels. It checks the exact three-band maxima. No reveal-depth
truncation is used.
It checks constants in the conditional Walsh implication and uniform
carry envelope, the explicit positive-integer cutoff counterexample,
the native distinct-sign source, the two high cells, exact exchange
histograms, artificial slice diagnostics, all seven original descent
witnesses, and all five native controls.

For the [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/band_transfer|source-preserving band transfer]],
band_checks.py regenerates complete native suffix/mixed-window error counts
and band energies at h12,14,16, the exact source pairs, eight high-height
carry-sensitivity examples, and all odd prefix words through h12 with their
merged-state source multiplicities. The least-residue proof is analytic;
its finite replay is a consistency check, not its universal warrant.

The arithmetic uses integers, Fractions, certified integer roots, and
bounded C++128-bit source arithmetic with integer Walsh coefficients.
Decimals display certified results only. Every obligation remains active
under python -O. Dependencies are the project Python environment, NumPy,
and a C++17 compiler supporting unsigned __int128. Inputs resolve from
the entry point and existing source-moment/native helpers; no external
input or network is needed.

Required witnesses are literal inputs in the maintained code. Outputs,
generated fields, executables and reports are disposable and go to
ignored output/ or the explicit --output-dir. No cached success is an
input. Full runtime is normally below two minutes on one CPU and below
2 GiB. --quick explicitly omits the h14/16 center and character checks,
including the native h16 isotropy counterexample.
The quick mode still runs all bounded Python band/window and prefix checks;
it omits the h14/16 full Walsh band transforms.

The written proofs supply the unbounded allocation and envelope
quantifiers. The computations support only their declared finite
checks and constants. All work is author-recorded; none proves a
uniform native payment, character estimate, later-block theorem,
pointwise exclusion, D16 or convergence.
