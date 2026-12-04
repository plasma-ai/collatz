---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence
title: "Native-input construction evidence"
desc: "Exact replay of exception ranks, Hankel witnesses, localized kernel majorants, coupled residue lifts, multiscale tails and same-original control laps."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T00:05:46Z
---

# Native-input construction evidence

[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence/main.py
```

The same command with `python -O` retains every mathematical predicate. The
suite takes a few seconds on one core with less than 1 GiB, using the repository
Python environment and the standard library. Default and `--quick` have the
same finite scope. It writes no disposable data into the corpus.

The checker recomputes all tests; `assets/exact_witnesses.json` preserves the
specified positive sources, binary words, determinant values and rational
bounds it compares with, not a cached success result. It contains no private
input. `util/checks.py` constructs the words and states exactly;
`util/multiscale.py` separately builds the coupled residue tree and checks
its projected cardinalities and distance-annulus bounds.

Coverage includes 4096 length-12 words and 49152 native edges; the renewed
depth and dense midpoint families; odd anti-diagonal Hankel minors through
order 48; the order-263 binary Gram witness; 8190 periodic words; 20480
centered minors; native kernel horizons 4 through 12 including actual
surviving sources; 1020 residue lifts; and 32 laps of each named native cycle.
General conclusions rely on the proofs of L12840-L12842 and the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/_index|native-input account]]. No finite check proves a positive native
integer exclusion, independent standing, or the whole original bank.
