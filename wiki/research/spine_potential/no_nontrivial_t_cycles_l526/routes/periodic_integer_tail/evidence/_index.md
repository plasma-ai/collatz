---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/evidence
title: Exact periodic-tail controls
desc: |
  Recomputes full joining words and parity guards, a fractional normalized
  carry with an integral terminal guard, periodic endpoint divisibility,
  stationary-template failure, and the finite stopping data that prove
  the all-horizon fixed-count obstruction at 27.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T16:41:27Z
---

# Exact periodic-tail controls

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/evidence/main.py|main.py]]: ...

***

The [mathematical account](../_index.md) proves the conditional consumer,
backward lattice and periodic bound. This deterministic author check uses
exact integers and rational numbers, with the shared `tools` harness.
It writes no output files and takes under a few seconds. From the repository
root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/evidence/main.py
```

The default is the complete check. The same command with `python -O`
retains every guard. The necessary small inputs are literal constants and
finite ranges in `main.py`; no discovery transcript or external checkout
is an input.

The checked domains are:

- The exact one-extra-one join from 3, two-extra-one join from 5, and
  signed 39-step joining word with source 515496738811. Every actual
  parity, endpoint, head formula and full ternary denominator is checked.
  The last source stays above its start throughout the displayed prefix.
- The 82-symbol control on source 1, built using the retained actual
  70-symbol word from 27 to 1. It checks both insertion locations, every
  integer raw carry, the zero terminal carry and the correct dyadic
  lattice, while exhibiting a nonintegral unscaled normalized carry.
- The four period triples `(A,K,B')=(2,1,8),(4,2,-2),(4,2,38),(5,3,-17)`,
  for one through four repetitions and terminal integers from -30 to 30:
  976 endpoint comparisons against direct reverse iteration. These are
  arithmetic controls, not asserted admissible joining words.
- The exact integral family with terminal defect `3^r`, for `1<=r<=12`,
  and the same-cell words `1010,1100` with fixed carry `2/7`.
- Every literal block of length one through four repeated one through
  three times in the first-hit paths from 1 through 27, including
  zero-count blocks: the direct state defect and both divisibility
  directions are compared with the actual endpoints.
- Every starting integer from 1 through 27 is iterated to its first 1,
  failing if a declared 1000-step bound is exhausted. The values of
  `s-2o` are checked individually. The complete 27 word and its join
  through 23 are independently replayed. These finite facts, together
  with the proved invariant (18), give the all-horizon obstruction;
  a finite search of candidate words is not substituted for that proof.
- As a separate finite check on the all-order source-3 argument, every
  candidate word with two extra ones is inspected at its first twelve
  cycle endpoints, times 4 through 15. This enumeration alone says
  nothing about later times; the proof on the owning page handles them.

These checks establish no nontrivial positive cycle, no universal signed
return supplier, and no independent verification tier.
