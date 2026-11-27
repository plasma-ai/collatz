---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence
title: "Evidence for ordinary original-bank reductions"
desc: "Deterministic exact checks of complete short-tail panels, a guarded nonpower word, later constant fibers and whole priced inverse banks."
tags: []
sources: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# Evidence for ordinary original-bank reductions

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/main.py|main.py]]: ...

***

The entry point checks the author-recorded short-tail reduction,
guarded nonpower merger and later-cut factorization. Run from the repository
root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/main.py
```

Optional groups are `--group short`, `--group nonpower` and `--group late`.
The default runs all of them. No reduced check is reported as the default.
Expected full runtime is about one minute, with resident memory below 2 GiB.
Only Python integers and the installed repository tools package are required.
Every obligation fails explicitly under ordinary or optimized Python.

The fixed word and parameter formulas are exact inputs in the code. The
short group checks all 1023 binary words through length 9 and 131043 ordinary
odd-original panels. The nonpower group reconstructs its entire ternary
guard, replays the native words at the finite exponent representative,
checks price and maximal burst, and reconstructs 17 exact CRT delay inputs.
No astronomical actual 2^N or 3^Delta is expanded.

The late group checks 96 literal panels and 170 paying endpoints, compares
two independent complete constant-fiber methods at four small clocks,
decodes every odd count at the two large endpoint cuts, and decides all 30
nonnegative-shift banks at their full residual even budgets. The compiler
includes every initial reserve, interrupted O run and separated E block.
A cap or precision exhaustion before a required completion is a failure.
The already paid large binary input and all four native control cycles are
separate calibrations. Shift-support monotonicity and the written price
factorization transfer these finite checks to the stated entire prefix.

Disposable JSON is written only to ignored `output/`. No saved success,
private path, search output or undeclared source is an input. A fresh run
reconstructs the original parameter. The written proofs supply the
unbounded implications; these computations confer no independent review.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|The mathematical owner explains how the three checks constrain the remaining original-source supplier]].
