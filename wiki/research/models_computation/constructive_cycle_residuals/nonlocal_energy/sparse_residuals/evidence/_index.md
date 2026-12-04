---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence
desc: "Exact source, finite-coefficient, literal-cost and native-control evidence."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T17:31:56Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py
```

The full run takes about two minutes, uses integer and rational arithmetic,
and needs the standard library and repository tools. No optional quick
mode changes its coverage. A failure raises an exception or returns a
nonzero status, including under optimized Python.

The data inputs `assets/local_word.json` and `assets/mountain_word.json`
are the complete exponent words of L9653 and L9657, selected by finite
counterexample searches. The checker
reconstructs its original numerators and exhausts the specified vector
families; no cached search verdict is consumed. L9654's compressed word
is specified directly by n=2119641,t=360180 in `util/shadow.py`. Its finite
coefficient table and rational logarithm bounds are recomputed from their
definitions. No enormous coordinate list is stored or assumed checked.

The default run also reconstructs all 1962 ordered primitive thin two-block
parameters with K<=17, all 3999 minimal one-block conductor gaps with
2<=K<=4000, the two calibration words, native integral controls and terminal
repetitions. The shared Checker stays active under `python -O`.

Finite coverage is distinct from each written unbounded reduction. This
evidence neither establishes the combined supplier nor verifies L526,
the general fixed-mass induction, or the external logarithm estimate.
No independent review or tier promotion is implied.

The signed-transfer legs also check L9657--L9659. The 971-letter word is
reconstructed with its original D and all 1380 coordinates. All 951510
pairs are visited directly. The 6996771580 odd support-three/height-two
forms are covered by the residue-bucket reduction in L9657: depth cap
103 and 282312896 signed residue-pair checks. No cached verdict or
stored numerator list is consumed. Small-word direct enumeration tests
the bucket decision separately. The surviving odd norm and its literal
compilation are reconstructed exactly, with coefficient costs checked.

Cut tests verify the exact five-edge counterexamples, the zero-fibre
inflation slopes, two-winding repair, 1268 signed-form jump tests, and
native nonzero/zero separation. The determinant leg checks the source
relation cofactors. Matching-window valuations are checked for every
rotation pair of the 41-letter, 971-letter and n=20,t=4 shadow sources.
Backward descent checks the valuation count and simultaneous crude
ratios; native local realizations are tested through depth fifteen.

Dual carries are rebuilt from the cyclic recurrence, retaining the
original denominator. The replay checks exact literal images, coefficient
parity, mass, height and support, as well as the zero and odd-boundary
guards. It covers 287 positive one-block cases, 1363 two-block cases,
808 shadow cases, and 641 residue classes over the small one-block
cases. Complete even fibre enumerations also cover the calibrations,
five-edge source, native controls and terminal repetitions. The enormous
fixed shadow is handled by its written trace and linear-cost formula
and the existing rational conductor certificate; its coordinate vector
is not expanded by the program.

The executable obligations use the shared Checker and explicit exceptions,
so optimization does not remove them. All modules resolve inputs from this
evidence directory, produce no tracked output, and need no private files.
Finite replay supports the stated fixtures; it does not prove the
unbounded fibre theorem or a universal source-selection inequality.

The block-transport leg reconstructs the same full 41-letter input,
checks its repeated-block edges and odd witness in quotient coordinates,
and enumerates all 289 ordered mixed-defect pairs, separating the one
exact zero from the minimum nonzero norm one. It also checks the native
controls, terminal words, both calibration words, and complete shadow
sources with (n,t)=(6,2),(10,3),(20,4), including their first three forward
differences. These tests support the finite failures in
[block transport](../block_transport.md); they do not prove an all-source
norm bound.
