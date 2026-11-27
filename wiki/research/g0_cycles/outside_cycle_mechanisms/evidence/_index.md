---
name: research/g0_cycles/outside_cycle_mechanisms/evidence
desc: |
  Exact finite checks of primitive control cycles, prime support and rank,
  escaping primes under unit-equation inflation, pair-set statistics,
  and denominator-clearing invariance.
tags: []
sources: []
created: 2026-10-26T04:47:49Z
updated: 2026-10-26T04:47:49Z
---

# research/g0_cycles/outside_cycle_mechanisms/evidence

[[research/g0_cycles/outside_cycle_mechanisms/_index|..]]

[[research/g0_cycles/outside_cycle_mechanisms/evidence/main.py|main.py]]: ...

***

`main.py` reads the exact cycles in `assets/controls.json`, verifies the
literal odd-step equations and complete shortcut least periods, and computes
prime valuations, pair-group ranks, sum and product sets, and multiplicative
energy using integer and rational arithmetic. It checks the stated prime
escapes and tests each anchor of the fixed-support inflation construction.
It also checks the two actual (3x+1) edges used against largest-prime
monotonicity, sign-normalization rank invariance, and denominator-clearing
invariance. Failed obligations return nonzero, including under Python
optimization. Expected runtime is a few seconds.

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/outside_cycle_mechanisms/evidence/main.py
```

Dependencies are the repository's `tools.Checker`, `evidence_parser` and
Python's standard library. There is no expensive or reduced mode.
The input stores exact expected witnesses, not cached success output.

This checks the finite diagnostics in the
[[research/g0_cycles/outside_cycle_mechanisms/_index|two finite-set arguments]].
It does not prove S-unit theorems, establish the unproved integer-specific
suppliers, or search all possible cycles. The general telescoping and scaling
arguments, and the coarse geometric inequality, are prose arguments on their
own pages; the finite computations are checks of their specialization.
