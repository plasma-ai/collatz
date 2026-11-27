---
name: research/models_computation/native_offset_descent/evidence
title: "Native offset descent evidence"
desc: "Re-runnable exact block certificates, rational and control witnesses, finite exceptional tests and compressed integer carry prefixes."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Native offset descent evidence

[[research/models_computation/native_offset_descent/_index|..]]

[[research/models_computation/native_offset_descent/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

The program uses Python integers and `Fraction`, plus the repository `Checker`.
Expected runtime is a few seconds. It needs no external data. All checks remain
active under `python -O`, and a failed obligation exits nonzero. It writes no
files. The exact inputs are the displayed block rows and word recipes, retained
as constants in `main.py`; they can be reconstructed from the mathematical
pages rather than from a discovery log.

## Checked clauses

- The ten offset-three rows of L9684 and the three additional rows in the
  repairs page: source cylinders, fixed valuations, decoded numerator and
  final shift, and every affine production line. Comparing slopes and values
  at the lower endpoint certifies the height formula on the entire stated
  half-line. Separately, 64 inputs in each cylinder replay all native divisions,
  endpoint equalities and full maxima: 832 finite integer branches.
- Exact cyclic assembly for the rational height-increase witness, the
  43-block balanced recipe of L9685, and the minus-one/minus-nine two-stage
  calibration. Both count and exponent totals, every native phase, ordinary
  nonintegrality of the balanced fixture, minima and whole maxima are checked.
- The finite exceptional test over $2\leq n\leq32$, $n\leq E\leq2n$
  with positive conductor: 234 types and 983 positive lower-conductor pairs.
  Direct modular powers and reduced divisor tests agree, with no exceptions
  in that finite domain. Actual orders are also computed directly for
  $3\leq n\leq8$, $\lceil n\log_2 3\rceil\leq E<2n$.
  This does not classify the infinite allowed sets in L9683.
- The three native-seam rational height fixtures, both listed positive
  $5x+1$ cycles, both listed $3x-1$ cycles, terminal repetitions of lengths
  one through seven, and the all-odd rational merge witness. The checks do
  not infer nonperiodicity from failure to find an orbit in a list.
- The exact failed repeated-offset numerators and all 63 words consisting of
  a $G$ target followed by at most five $B/G$ targets at the original cut.
  These are failures of the specified decoder, not of every possible repair.
- L9686's 608 integer prefix pairs with $3\leq L\leq40$ and odd
  $1\leq t\leq31$: exact valuations, compressed states, whole-prefix
  charges and the next target exponent.

The all-parameter proofs, including the unbounded rational family, are on the
claim pages. Finite controls supplement those proofs. Neither passing this
entry point nor any retained rational cycle supplies universal integer source
coverage, an infinite native return, or an independent verification tier.
