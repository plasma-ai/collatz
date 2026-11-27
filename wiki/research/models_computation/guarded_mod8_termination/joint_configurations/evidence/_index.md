---
name: research/models_computation/guarded_mod8_termination/joint_configurations/evidence
desc: "Exact reader, Rees, killed-component and rational-tail checks with their finite scope."
tags: []
sources: []
created: 2026-10-25T00:01:28Z
updated: 2026-10-25T00:03:00Z
---

# research/models_computation/guarded_mod8_termination/joint_configurations/evidence

[[research/models_computation/guarded_mod8_termination/joint_configurations/_index|..]]

[[research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py
```

The full run recomputes every table with exact integer or rational arithmetic.
Expected runtime is under five minutes and peak resident memory under 2 GiB,
with one computational thread. The optional `--quick` run omits the K=8
period sweeps and the max-plus probes; it does not certify those clauses.
Use the repository Python environment, including NumPy; nothing is downloaded.
Failures are reported by `tools.Checker`, with an invariant guard that remains
active under `python -O`. Output goes only to ignored `output/`.

## Checked mathematical scope

- Seven finite marked groups: construct the normal closure and quotient,
  then check the reader identity on all 511 padded words through length eight.
- The explicit length-parity interval with atom masses 1/5 and 4/5;
  all 255 canonical reset-to-S3 crossing products through length eight.
- The eight adjacent-11 Rees transformations; 32 exact Gaussian-integer
  energy identities and 24 Fourier recurrences checked against direct sums;
  the specified progression with M=7 and 2^16<=V<2^17, separated by bit length.
- All 11,774 nondecreasing block paths through Rees/S3/Rees on the 255
  canonical words through length eight, including initial and terminal
  strict runs; all 255 reconstructed full matrix products. Identity-reader
  return words are checked for five marked permutation pairs and both
  Rees last-index slices. The tensor and unbounded-component-count statements
  rest on their algebraic proof, not this finite domain.
- Complete actual K=6 and K=8 binary carry periods. The input numerator is
  -b from (110)^K 10; replacing it by -1 on a composite denominator is
  not allowed. The affine parameters are separately recomputed. All
  group/phase/previous-bit window counts through length ten are rebuilt,
  compared entrywise, and checked for total mass and marginal consistency.
  Both the positive brackets and the displayed negative longer-window
  witnesses use logarithm bounds verified by integer exponentiation.
- Exact bounded-killed macro counts and zero-run-square sums on both walls;
  the full marked S3 x Aff(Z/9) joint period on the actual K=8 tail.
- Three specified max-plus pairs: exact periodic maximum-cycle means,
  followed by three fixed finite iid samples of length 262144. The
  samples are diagnostics, not confidence intervals or limiting-rate bounds.
  Missing entries use an absorbing negative-infinity sentinel; all finite
  products in this input domain stay far above its threshold.
- The positive cycles of 3x-1 on 5,7,10 and 5x+1 on
  17,43,108,54,27,68,34, including cyclic absence of parity block 111.

## Inputs and limitations

`assets/inputs.json` declares the walls and finite sample domains.
`assets/reference_tables.json` retains exact expected quotient, period,
matrix-path and arithmetic data from the formulas in the proofs.
`assets/window_counts_k6.json` and `assets/window_counts_k8.json` retain
every decorated count, indexed first by window length and then by
`((group*2+phase)*2+previous)*2^ell+window_value`. The S3 enumeration is
breadth-first from the identity, with generators (01),(012) in that order.
The complete cyclic count, not the binary-period count alone, is consumed.
These arrays are mathematical inputs compared against fresh regeneration;
cached success output is neither retained nor used as a warrant.

The finite tests exercise conventions and certify the stated finite tables.
They do not prove the universal reader law, the martingale estimates,
weighted truncation, the highest-degree argument, general endpoint support
closure, or Conjecture 4.13. The corresponding claims retain mathematical
arguments at author standing. There is no independent verification record.
