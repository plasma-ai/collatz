---
name: theory/models_computation/source_elimination/L12457_ordinary_odd_excess/evidence
title: "Odd-count excess: exact checks"
desc: "Replays the originally priced return counterexample, finite multiplier bounds and four complete signed control cycles."
tags: []
sources: []
created: 2026-10-30T06:37:04Z
updated: 2026-10-30T06:36:59Z
---

# Odd-count excess: exact checks

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/_index|..]]

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/evidence/main.py|main.py]]: ...

***

The deterministic entry point uses exact integers and no stored success
output. It reconstructs the R328/Q86 prefixes, first hitting clocks,
relative odd counts and eventual two-cycle; tests the excess multiplier
bound along trajectories from 1 through 1000; tests the sharper bound
at all 38890 pre-entry states from 3 through 1000; and replays every
point, full affine constant and inverse divisor of the four control cycles.

Run `main.py` as on the claim card, with the repository Python environment.
The full run takes a few seconds or less and needs no external input or
large data. It has no reduced quick mode. Failed checks exit nonzero
under ordinary Python and under `python -O`. Finite samples test the
formulas and the explicit witness, not the universal convergence criterion;
that criterion has the separate proof. This is author evidence only.
