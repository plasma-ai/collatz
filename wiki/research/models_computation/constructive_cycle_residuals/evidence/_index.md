---
name: research/models_computation/constructive_cycle_residuals/evidence
desc: "Re-runnable exact tests of literal residual coefficients, a finite word cell, native controls, fixed large witnesses, and reset obstructions."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/constructive_cycle_residuals/evidence

[[research/models_computation/constructive_cycle_residuals/_index|..]]

[[research/models_computation/constructive_cycle_residuals/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/evidence/main.py
```

The same checks run under `python -O`. The optional `--quick` omits only
the geometric rejection searches listed below and prints that limitation;
the default invocation runs every declared check. Only Python's standard library and
the shared `tools.Checker` harness are required. The checker retains full
conductors and never uses a numerator-conductor gcd or a reduced
denominator to choose a residual. It streams the large word, retaining
only coordinates used by its fixed witness.

The default run checks:

- The words \((1,2,2)\), \((1,1,3)\), and the two interleaved
  three-block calibrations, including direct rotation-numerator
  reconstruction independent of recurrence propagation.
- All 41 lengths \(2\le K\le100\) with
  \(A_K=\operatorname{bit\_length}(3^K)\) and
  \(A_K-A_{K-1}=1\), using word \(1^{K-1},A_K-K+1\).
  This finite test does not discharge L1060's qualified L328 premise.
- All 2883 positive-conductor words over \(\{1,2,3\}\) of lengths
  one through seven, every constructed vector, its parity and coefficient
  cost, and the maximum-rotation height bound when all rotations exceed
  one. Exactly seven terminal repetitions collide in this domain.
- Every coordinate of the four complete native integer controls, plus
  two terminal controls. All collide. Their carry lifts are independently
  compared to full-conductor residues through depth 20, including the
  stated first zero depths.
- Two fixed literal vectors, with exact strict inequalities and costs.
  One uses the existing input at
  `wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.
  The other uses [the retained rising word](assets/rising_word.json), of
  length 190537 and weight 301994. Its first 190536 exponents are the
  exact string in that file, and its last exponent is 73325. The string
  was selected by `random.Random(1)`, taking exponent two when the next
  random float is below 0.2 and one otherwise; replay uses the retained
  exact input, not the generator or an external source.
- The reset delay family for \(L=1,2,5,10,30,100\), additional integral
  and nonintegral seeds, and complete reachability of the eight-state
  correction graph with \(D=5,c\in\{26,28\}\).
- A finite localization test on
  \(((1,2)(1,1,2)^2)^{23817},40007\), also of length 190537
  and weight 301994. The three smallest extended coordinates are the
  block quotients at starts 0, 2, and 5. All 320 nonzero coefficient
  vectors of mass at most four on those three entries and the literal
  constant one fail the strict norm condition \(H<1\), after
  excluding exact zero values. The nonlocal pair at positions 0 and 8
  nevertheless certifies, with exact 2-level 261977. This is only a
  finite bottom-list obstruction, not a whole-list support barrier.
- The finite geometric rejections on the two exact retained inputs:
  walk-neighbor guarded quads and the defined 32-step greedy repair on
  the composition word's bottom 600 rotations; all 699 eligible
  near-return windows and their failure to retain both bottom endpoints;
  and all pairs and guarded quads on the rising word's bottom 200
  extended coordinates. The default run reconstructs the actual bottom
  lists and uses the finite exact rejection algorithm in
  `util/geometric.py`; it does not trust a stored failure verdict.
- The full 33-step guarded ternary path in
  [ternary_path.json](assets/ternary_path.json), including exact division
  and parity at each step, its cleared coefficient mass, and its final
  strict residual inequality. This is a fixed witness, not a rerun of a
  finite beam search or a claim that the beam succeeds uniformly.

The infinite arguments are
[[theory/models_computation/L5530_literal_rounding_residual/_index|L5530's conditional coefficient construction]]
and
[[theory/models_computation/L5532_seeded_ternary_reset/_index|L5532's escape criterion]].
These finite tests confer no independent tier and prove no noncollision
statement outside their declared range. The carry-potential obstruction
has its own
[[theory/models_computation/L5531_local_carry_potential_obstruction/evidence/_index|rational-certificate entry point]].

`assets/README.md` and `util/README.md` describe the files in those
folders.
