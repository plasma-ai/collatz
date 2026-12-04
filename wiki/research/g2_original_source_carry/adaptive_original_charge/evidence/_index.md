---
name: research/g2_original_source_carry/adaptive_original_charge/evidence
title: Exact original-source charge and reset evidence
desc: Reconstruct positive originals and check independent clocks, resets, primitive cancellation, relative-cost budgets and native controls without private inputs.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact original-source charge and reset evidence

[[research/g2_original_source_carry/adaptive_original_charge/_index|..]]

[[research/g2_original_source_carry/adaptive_original_charge/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

This deterministic single-threaded run uses exact integers and fractions,
the standard library and `tools.Checker`. It takes a few minutes. It
reads no private files and stores no output. Required inputs are the
literal words and rational constants in the local helpers.

- `util/core.py` reconstructs the full P I^6 cylinder, its fixed source,
  all 81 ternary classes, the generic least-member price counterexample,
  and every pair of independent cut clocks on W_r W6 for r=6,9,16,32
  at F and the four mixed-head states. Native signed cycles at 1,5,17
  and quinary cycles at 1,13,17 are replayed with their own coordinates.
- `util/size_charge.py` checks the first-block size bounds, the two
  reached budget-failure edges and the explicitly local cyclic families.
- `util/boundary_stopping.py` and `util/first_passage.py` retain one
  original on each complete path (W12 W8)^12, (W6 W20 W7)^12 and
  (W6 W7 W8 W12 W20 W32)^8. They check every completed group and
  report unfinished suffixes. Further tests cover long blocks through
  r=192 and even gaps k=4,12,24,48 outside the W language.
- `util/drawup.py` exhausts the six-letter block alphabet
  {6,7,8,12,20,32} through four blocks, then replays the retained
  extrema with their fixed originally paid sources.
- `util/reset_words.py` exhausts residue bijections for precisions 1..9,
  selects exact-depth residues L=2,4,6,8,12,24,40 and five declared
  source words. It reconstructs full positive originals only for
  L=2,4,6, using exact compressed alternating-word cylinders.
- `util/reset_precision.py` reconstructs guarded depths L=1,2,4,6,
  checks primitive original contact, complete negative guards and the
  first-reset size and relative-cost bounds, and tests the scoped
  height-one, window, dual-limit and modified-map failures.
- `util/relative_charge.py` reconstructs the least positive
  three-divisible lift of each complete unpadded input cylinder on
  six fixed paths and 96 seeded eight-block paths. It checks 8864
  completed first-passage groups and finite product budgets, 6710
  primitive source-center transitions on the six fixed paths, the
  reached rising edge, and native cycle relative costs. The paths and
  seed 5284697 are part of the retained mathematical inputs.

Except in `relative_charge.py`, the positive completion rule is the least three-divisible lift with
one, two or three added periods after twice-length zero padding. Full
input D is checked by a whole-future cutoff, not a finite depth maximum.
All source prices refer to the unchanged original. These fixtures are
not asserted to be divergent minima or infinite positive realizations.

The all-clock inequalities, arbitrary-input margin, rate equivalence
and reset isometry have written proofs in L4695-L4697; primitive reset
height, relative cost and the conditional product budget are proved in
L4698-L4699. Finite replay does not supply an infinite summable source
envelope or cofinal-H2 input, and is not independent verification.

`util/README.md` describes the files in `util/`.
