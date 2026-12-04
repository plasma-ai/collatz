---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence
title: "Nonlinear comparison evidence"
desc: "Optimizer-free exact replay of Newton tails, rational digit duals, nonlinear source rows, modular lifts, joint guards, resultants and native controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:02:02Z
---

# Nonlinear comparison evidence

[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/main.py
```

The default and --quick modes run the same finite checks. The repository
Python environment and standard library suffice; no optimizer or LLL is
required. Runtime is typically seconds on one core with less than 1 GiB
of memory. Integers and Fractions carry every acceptance comparison.
Failures remain nonzero under python -O.

The retained inputs are mathematical witnesses, not cached success logs:

* window_energy.json contains exact positive rational edge duals for
  widths 1,2,3, with 9,35,267 atoms. Replay checks each actual edge,
  positivity, total mass, every window coefficient and every free boundary.
* nonlinear_comparisons.json contains 428 nonzero evaluated rows with
  their formal coefficients, binary words, compatible original, degree,
  complete cost and integer roots. The 319 arithmetic guards and 167
  prime-guarded rows are checked exactly. Exploratory logarithms in the
  input are ignored; price comparisons use exact arithmetic.
* modular_lift.json and pencil_lift.json contain 185 lifts each. The
  latter includes 93 image spaces without a constant, of which 49 are
  proper planes. Replay reconstructs odd normalization and every charged
  combination, with 30 non-excluding positive-control lifts in each set.
* guard_tuples.json specifies all 1105 projective planes over primes
  3,5,7,11,13,17,19, and the three-row same-original witness with fully
  prefix-compatible candidate roots. The checker reconstructs the plane
  classification and the full example, including its cost.
* persistence.json contains two coprime successive-prefix pairs on one
  original and three affordable source-aligned control pairs. Resultants,
  their orders, degrees and rational evaluations are recomputed exactly.

Newton-tail coefficients through order 30, the positive source 198535,
and the native cycle controls are reconstructed directly. The four native
cycles have lap lengths 2,7,3,3 and final D values 4,2224,-36,-48;
their fixed K_SR banks fail at odd times 98,111,80,88. These checks
do not assume native-five skip-free jumps.

The duals and comparison rows were constructed by finite exact arithmetic
with numerical search used only for discovery; the retained rational
certificates and integral rows replace that search. The resultants and
lifts likewise have all required inputs here. Nothing reads a private
scratch file, network source, checkout-specific path or saved PASS banner.

This is author-recorded evidence for L12836--L12839 and the associated
finite limitations. It neither proves universal root avoidance nor
constructs a whole original bank. The all-order and all-length theorems
depend on their written proofs; finite successful rows cannot establish
an untested supplier.
