---
name: research/models_computation/guarded_mod8_termination/reset_configurations/evidence
desc: "Exact rational tails, finite reset monoids, nonnegative kernels and counterexamples for the curvature and reset comparisons."
tags: []
sources: []
created: 2026-10-25T01:23:25Z
updated: 2026-10-25T01:23:25Z
---

# research/models_computation/guarded_mod8_termination/reset_configurations/evidence

[[research/models_computation/guarded_mod8_termination/reset_configurations/_index|..]]

[[research/models_computation/guarded_mod8_termination/reset_configurations/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/reset_configurations/evidence/main.py
```

The default run reconstructs all declared objects, including both K8 sweeps.
It takes about fifteen seconds with one numerical thread and less than 2 GiB
of resident memory. It needs the repository Python environment and NumPy,
with no network or Lean. `--quick` omits the two complete K8 sweeps and
prints that reduced scope. All invariant guards remain active under
`python -O`; the entry point uses `tools.Checker` and fails on a failed guard.

## Exact inputs and coverage

`assets/inputs.json` specifies the two actual rational walls, the cyclic
controls, and the finite diagnostic domains. The wall centers are
`-4301599/545747` for `(110)^6 10` and `-410819791/62031299` for
`(110)^8 10`. Their binary periods are 545746 and 13485010. The checker
recomputes the affine parameters, binary digits and joint reader periods;
it never substitutes a random word or a different rational numerator.

`assets/reference_counts.json` retains every decorated count and each
named witness from the deterministic period reconstruction. These tables
are exact comparison inputs, not a saved success record: every invocation
regenerates all counts and compares each entry. The inputs contain:

- All 144 marked-S3/adjacent-C3 two-bit counts and the maximizing witness.
- Both 108 one-bit and 324 macro counts for the one-letter-reset lift,
  including the negative K6 bracket and positive K8 minimum.
- All 324 forward-base/backward-column counts for each multi-letter-reset
  wall, with the attaining decoration and positive rational minimum.

`util/last_bit_checks.py` also reconstructs the rank-one base monoid,
the corrected C3 return word, the 111-count Gram matrix, all canonical
factors of the 36-element reset monoid, 972 exact reduced-kernel identities,
the rational weighted-loss characteristic polynomial, and the rank-one
base's six actual transition brackets. Its 100 seeded two-dimensional
ancillary-unitary trials use floating arithmetic only as diagnostics.
They do not prove the universal norm inequality.

`util/reset_checks.py` reconstructs the 90-element monoid, its three column
types and backward actions, the exact 21-state transient resolvent, and
486 reduced-kernel identities. It checks the reset-profile overlap by
rational arithmetic and checks irreducibility and aperiodicity of the
18-state group/base chain. At 258 positions on each tail, including the
period boundary, direct first-reset look-ahead independently checks the
backward column recurrence. This finite cross-check does not replace
the complete period count.

Both helpers import the retained group and actual-tail constructors from
`wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/util/`.
All paths are resolved from the script location in an ordinary clone.
Only disposable JSON is written to ignored `output/`.

## Mathematical scope

The finite checks support the explicit algebraic examples and actual-tail
brackets in L1227--L1232. The universal curvature, minimal-ideal,
reset-column, arithmetic-conditioning and polynomial-comparison assertions
require their retained proofs. In particular, the checks do not prove
general Rees support closure, independence of two different reset readers,
positive relevance at arbitrary killed boundaries, or a wall supply.

The controls are the positive shortcut cycles 5,7,10 for 3x-1 and
17,43,108,54,27,68,34 for 5x+1. Their arithmetic and cyclic 111 avoidance
are checked; no termination certificate is produced for either.
The comparisons use finite positive guarded CRT numerals. The rational
centers prescribe their low residues, and inserted return words expose
coefficients without asserting a new positive Collatz orbit.

[[research/models_computation/guarded_mod8_termination/reset_configurations/_index|The mathematical account links the precise claims and remaining interfaces]].
