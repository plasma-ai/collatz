---
name: research/models_computation/weak_proper_interpretations/tilted_segments/evidence
desc: "Exact initialized parity and digit-window checks, readout and variance counterexamples, with separate descriptive sampling probes."
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:20:51Z
---

# research/models_computation/weak_proper_interpretations/tilted_segments/evidence

[[research/models_computation/weak_proper_interpretations/tilted_segments/_index|..]]

[[research/models_computation/weak_proper_interpretations/tilted_segments/evidence/main.py|main.py]]: ...

[[research/models_computation/weak_proper_interpretations/tilted_segments/evidence/probes.py|probes.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/tilted_segments/evidence/main.py
```

The entry point runs exact parity inversions through nine bits for 3x+1,
3x-1 and 5x+1 at two positive actual prefixes, and exact internal-window
counts for every parity word through five bits. It checks 8340 underlying
interfaces, the readout-visibility counterexample, paired-word variance
counterexamples and the reciprocal diagonal map's failing even edge.
It uses the shared Checker, raises on failed exact obligations even under
optimization, and writes no products. Finite tests do not replace the
written positive-cone argument or prove any of the open arithmetic inputs.

`probes.py` also supplies three explicitly numerical modes. Their retained
outputs are descriptive first tests, not independent verification or proof
premises. All reruns take a user-chosen `--output` path:

* `samples --J 1500 --S 1200 --seed 120312` reproduces `assets/samples.json`:
  digit and block frequencies, sample-level errors, residue distributions
  and finite-state transition reward means.
* `fourier --S 30000 --seed 120312` reproduces `assets/fourier.json`:
  sampled coefficients at 32 fixed odd frequencies through 63. The
  sampled maximum does not bound the maximum over all frequencies.
* `exact_fourier --J 18` reproduces `assets/exact_fourier.json`: exhaustive
  parity weights at p=3/4 followed by a floating FFT. Here "exact" means
  exhaustive weights, not exact real Fourier arithmetic or a certified
  rounding bound.

The Fourier modes use the truncated inverse-parity law with its final
parity fixed to zero, not the stationary law one dyadic level deeper.
Sampling errors and correlations between blocks within one sample remain
distinct. No universal normality, Lyapunov or variance claim follows from
these files. The standard evidence entry point never reads the cached
sample results as a source of success.
