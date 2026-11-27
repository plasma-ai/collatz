---
name: research/g0_cycles/nonaffine_words/phase_admission/evidence
desc: "Portable exact replay of variable-defect and source-phase certificates, finite failures and controls."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:52:53Z
---

# research/g0_cycles/nonaffine_words/phase_admission/evidence

[[research/g0_cycles/nonaffine_words/phase_admission/_index|..]]

[[research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py
```

The full run takes about half a minute on the reference environment; allow a
few minutes on slower machines. It uses the repository Python environment,
NumPy for finite integer arrays, and python-flint for certified Arb balls.
It needs no network, optimization solver, Lean build or private state.
The checks explicitly raise on failure and remain effective under `python -O`.

The entry point checks 729 loop identity/valuation cases, four enlarged
defects, the whole period-31202 certificate, 36840 primitive quotient cases,
1298 small binomial geometry cases, 10568 binary valuation pairs, every
relevant binomial bound on two 15601-letter words, 86103 short native words,
169 retained native sources, 21 short-repeat words, single-lag failures,
nearby-lag repairs, literal controls and the large norm comparison.
Written proofs supply the universal algebraic statements; finite tests do
not prove the open native supplier or ordinary source coverage.

The assets `binary_15601_block64.json` and `binary_15601_block256.json` are
literal binary words reconstructed from the specified block shuffle. The
asset `short_repeat_words.json` contains 21 literal words; their discovery
used connected Euler subgraphs of the binary de Bruijn graph. Replay verifies
their counts and all cyclic length-9 factors directly, so the discovery
optimizer is unnecessary. Array positions 2,13,20 name the three stated
single-lag failures. These inputs are witnesses, not cached success output.

The 169 existing native sources are read by their corpus paths under
`nonaffine_words/native_traces`, `source_constraints` and
`antiperiod_admission`. Their cycles and native forcings are reconstructed;
stored success or forcing fields are not accepted as verification.

Local helper code lives in `util/`. Disposable summaries go only into ignored
`output/`. The complete binomial enumeration reduces infinitely many exponent
translations to actual segment sums, uses inverse symmetry for clock shifts,
and compares exact integer bounds. Arb is used only for the separately
declared norm comparison; no rounded display decides an integer exclusion.
