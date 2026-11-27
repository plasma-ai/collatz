---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/evidence
desc: |
  Reproducible exact signed-predictor calibration, phase maxima and
  four-class experiment. Retains all 40,000 seeds, exact endpoints,
  selection counts and algorithms; recomputes both permutation nulls.
tags: []
sources: []
created: 2026-10-27T10:28:19Z
updated: 2026-10-27T10:28:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/evidence/main.py
```

Use `--quick` for 800 excursions and smaller calibration ranges; this checks
the construction but not the full experiment's verdict. Expected full runtime
is under two minutes on a recent laptop, with peak memory below 2 GiB.
The compiler must support C++17 and `unsigned __int128`; Clang and GCC do.
Python and NumPy come from the repository environment. No network, external
data, arbitrary-precision C++ library or Lean build is needed.

`util/sample.cpp` screens literal finite integers with checked 128-bit
arithmetic, calibrates every requested seed using separately maintained
modular residues and carry, and rejects any arithmetic overflow. The exact
selection rule and SplitMix64 constants are in that source.

`util/localize.py` reconstructs selected paths with Python integers and checks
their endpoints, first-exit property and pairwise disjoint observed traces.
It checks fast residues against literal modular inverses, the carry against
rational sums, and lag masks against individual base digits. It enumerates
all finite words through length ten in both bases, tests both signed
continuations, and checks the three negative cycles. Its full Fourier
transforms are numerical calibrations of the separately proved formula.

The same helper computes the seven signed correlations, joint mutual
information, carry information, low-plus-carry information, 199 row shuffles,
199 whole-excursion shuffles preserving cell, length and odd count, and
excursion bootstrap intervals. Statistical estimates are floating point and
have only the finite scope stated on the [experiment page](../experiment.md).

The 16 `assets/seeds_*.tsv` tables retain every selected seed, candidate
counter, burn-in, length, odd count and exact endpoint. These are exact replay
inputs, not success logs. `selection_counts.tsv` retains the finite census
to be independently regenerated; `parameters.json` describes its fixed
parameters; `old_layer_maxima.json` gives the finite maximizing witnesses.
No input is identified by a hash. `main.py` regenerates the full selection
before comparing those inputs and rerunning the computation.

The entry point exits nonzero on a failed obligation, including under
`python -O`. All disposable files go to `output/`, or to the explicit
`--output-dir`. It certifies no infinite-tail assertion.
