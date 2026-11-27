---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs
title: "Arithmetic repair evidence"
desc: "Exact native words, composable input offsets, restricted cost and prefix obstructions, rational entry and control cycles."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# Arithmetic repair evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py|main.py]]: ...

***

This is author evidence for L5288-L5291 and the displayed cut examples in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|the arithmetic repair argument]].
Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py

The default runs every check and has no quick mode. The same obligations
execute under `python -O`. Dependencies are the standard library, the
repository's `Checker` and `evidence_parser`, local `util` modules and
`assets/native_words.json`. The asset holds five literal input/word witnesses,
not cached success results; their construction and every native guard are
recomputed. The program writes no outputs. Expected runtime is under one
minute with memory below 1 GiB.

## Exact finite scope

- Variable-run algebra: 270 identities over even run lengths 2 through 20,
  following O counts 0 through 8, and the three multiplier/sign systems.
  The parameter residues are exhaustive modulo 3^m for 1<=m<=7; 990
  parameter-difference valuations use 0<=l<k<=44.
- Composition: two literal double-edit witnesses at initial reserves 3 and 4,
  both with second E run 1264. The isolated candidates fail their exact
  ternary denominators; the joint candidate is native and pays below R/4.
  Their earlier forward cuts and the full original rank are checked. Eight
  short-family native inputs at reserves 2 through 9 distinguish the two
  paying cases from the six nonpaying cases.
- Cost: the three nonvacuous single-gadget witnesses have reserves 6,7,8
  and E runs 3^(i-1)-1. Every step's positive-offset product, the cut and
  denominator identities, and actual rank payment are checked. The binomial
  majorant is tested at all 2<=R<=150 and 0<=e<R, totaling 11324 pairs.
- Prefix obstruction: all 3720 combinations of even a in [2,60], r in
  [0,30], and shared prefix E,EO,EOE,EOO check the exact congruence or
  valuation. The known length-28 overlapping quarter pair verifies the
  boundary of this restricted obstruction.
- Rational entry: 600 distinct inputs w/3^k, with
  w in {1,5,7,11,25,28223}, 1<=k<=60, plus w=1 through k=300.
  Every rational step, reduced denominator and exact O count is checked.
  The fixtures 1/9, 1/3^12, and 1/3 distinguish opposite phase, one
  matching phase, and entry to physical zero. No general convergence of
  integer entries is tested or used.
- Cuts and controls: the four literal cuts at originals 224,896,928,18560
  have normalized ranks 160,808,496,26426. These are co-orbit certificates;
  no minimal-clock statement is attached to odd-part normalization.
  The native 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and
  17 are replayed on their correct shifted lattices.

The all-parameter consequences use the owning proofs. No all-word search,
uniform delay bound, universal source selector, Collatz proof or independent
review standing follows from the finite checks.
