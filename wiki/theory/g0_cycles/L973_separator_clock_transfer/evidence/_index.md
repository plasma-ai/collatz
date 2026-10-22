---
name: theory/g0_cycles/L973_separator_clock_transfer/evidence
desc: |
  Exact finite checks of the separator carry, integer branch realization,
  intermediate height, unit classification, copied-step divisibility and
  explicit positive family.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# theory/g0_cycles/L973_separator_clock_transfer/evidence

[[theory/g0_cycles/L973_separator_clock_transfer/_index|..]]

[[theory/g0_cycles/L973_separator_clock_transfer/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L973_separator_clock_transfer/evidence/main.py
```

The driver uses Python integers and `Fraction`, plus the repository's
`Checker` and `evidence_parser`. It needs no external data and writes no
files. Expected runtime is under ten seconds. The full default check has
no reduced mode.

It independently executes the shortcut map for accepted inputs, compares
the formula with branch-by-branch inversion, checks automatic positivity
and the bound on every intermediate value of a decreasing block, and
checks unit classification
for `2<=r<=10`, `1<=b<=32` and every `0<=t<b`, and checks the explicit
family for `0<=s<=3` with the exact words, endpoints and clocks.
The finite acceptance check uses `2<=r<=6`, `1<=b<=8`, all valid `t`,
and signed endpoint differences from `-4` through `4`.
It includes positive and negative differences, accepted and rejected
integer guards, and a mutation dropping the literal one.

These computations test identities and boundary cases; the unbounded
statement follows from the written proof. They do not construct a
periodic coalescer or check any cycle exclusion. Failures return nonzero
also under `python -O`.
