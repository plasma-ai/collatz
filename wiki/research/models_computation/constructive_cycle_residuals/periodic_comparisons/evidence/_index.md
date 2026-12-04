---
name: research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence
desc: "Exact replay of comparison catalogues, literal witnesses, source-prefix fibres and complete native controls."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:07:52Z
---

# research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|..]]

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/main.py
```

The default and `--quick` have identical coverage. Exact Python integers
and `fractions.Fraction` are used with the repository's shared Checker.
Expected runtime is under two minutes on an ordinary workstation, single
threaded and below 4 GiB. Explicit failure guards remain active under
`python -O`; any failed group returns a nonzero exit.

The two inputs in `assets/witnesses.json` are comparison bit strings and
literal vectors obtained by exact inverse construction on the specified
five-coordinate sources. They are witnesses, not saved success output.
Replay reconstructs both cycles and each comparison, checks the first
parity mismatch, and verifies every numerator and coefficient cost.

The full check includes both minimal-length exclusions across all odd
rotations; inverse-catalogue agreement with all binary comparisons through
length 12; all candidate constants through length seven; twenty complete
source fibre subjects; thirty boundary swaps; all four native integral
controls and terminal repetitions; both padding families through t=24;
and the below-one all-zero-tail correction. Interface checks retain the
fixed-modulus, native-modulus and endpoint-interval counterexamples.
Dilute one-block tests cover K=2 through 50 with the least admissible final
exponent; these finite tests imply no all-K theorem.

The infinite rejection class and construction formulas have their
mathematical proofs on the claim pages. No executable check establishes
ordinary-source forcing or independent verification. The driver writes
no success cache into the corpus and consumes no private paths.
