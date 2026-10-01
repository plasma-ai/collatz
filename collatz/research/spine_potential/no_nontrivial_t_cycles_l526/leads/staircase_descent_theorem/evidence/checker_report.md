---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/checker_report
title: Staircase definition checker
desc: |
  Checker summary: the filed census reproduced (7 cells, 205,174
  words, 18 closures), C1–C5 all pass, all eleven twin lifts routed,
  binary witnesses k <= 20 excluded by the graded-staircase
  predicate; no consumer shrinkage obtained. Regenerated into
  checker_output/ by checker.py on each run.
tags: []
sources: []
created: 2026-07-31T16:58:06Z
updated: 2026-07-31T16:58:06Z
---

# Staircase definition checker

***

The defect-ledger rewrite in `DEFINITION.md` was checked with exact integers.

Filed census reproduced: True across 7 cells and 205174 words.
Uniform D1/D2 and formula B: True / True.
Twin router: True (11 lifts).
Binary witnesses explicitly staircase-excluded: True.

Every closing lift reduced in popcount(x) legal cell moves to a K-term normal staircase state satisfying the formula bound.  No twin lift was excluded.

Load-bearing limitation: before imposing the ledger invariant, the normal family has exactly C(A,K) possible staircase supports, the original word domain.  Imposing the invariant is exactly S(w)=x|Delta|.  The definition is coherent but tautological as a descent; it supplies no shrinkage to the small-order/determinant consumers.

Probe decision: definition-contract-survived; descent-mechanism-not-obtained.
