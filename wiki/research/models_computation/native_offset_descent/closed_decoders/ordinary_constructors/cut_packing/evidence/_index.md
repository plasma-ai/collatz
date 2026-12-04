---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence
title: "Exact cut-packing and transient evidence"
desc: "Integer and rational certificates for one-state comparisons, cut packing, run exclusion, conditional continued fractions and native transients."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Exact cut-packing and transient evidence

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/main.py|main.py]]: ...

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/routing/_index|routing/]]: Finite shift, macro-slope and lower-slope certificate domains, with their non-coverage scope.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence/main.py
```

The full deterministic suite normally takes five minutes and less than1 GiB.
It uses standard-library exact arithmetic and gmpy2 through the held
L2920 logarithm helper. It reads no cached success files and writes no
retained output. Every obligation remains active under Python optimization.
The expected result is `ALL CHECKS PASS` and exit0; this is author evidence,
not independent verification.

The suite covers all7350 one-state word pairs;79334 exact small-period
tests and300 stopping thresholds for the spread512 exclusion;3248 common
continued-fraction digits at16870 binary bits and511 small-period tests
for the conditional spread3 exclusion; the twenty-run constants and three
literal-positive rational controls;400 fixed-Q stopping thresholds; the
two exact native tails, their symbolic coefficients and parity exits;
ten reconstructed ordinary finite sources with every production checked
through terminal arrival; and all36480 declared mixed-return candidates.
It also checks deterministic phase-window, rational-scaling and finite-path height controls. The signed and5x+1 controls belong to the separately retained ordinary-constructor evidence.

The logarithm helper is read by repository path from
`wiki/theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/continued_fractions.py`.
Its exact small-sum check is rerun; only its `log_interval` routine is
consumed. The original million-bit L2920 certificate is not rerun, and
neither L2919 nor L2921 is verified by this suite. L9728 remains conditional.

The code's finite domains do not prove their infinite extensions. Those
reductions are in L9727, L9729, L9730 and L9731. The retained search proves
only the absence of an exit in its specified finite families and old H/G
states. No source-dependent selector or ordinary source coverage follows.
