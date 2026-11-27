---
name: theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/_refutation
title: "Universal stopping of a linearly weighted orbit height \u2014 refutation"
desc: "Three literal positive integers pass P16 while their specified linearly weighted heights never decrease."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# Universal stopping of a linearly weighted orbit height — refutation

Let \(\delta=19-10\log_2 3>0\). Exact literal trajectories give:

| \(m\) | First ordinary dip \(\sigma\) | First P16 rank drop |
| --- | ---: | ---: |
| 63728127 | 237 | 1 |
| 2081751768559 | 382 | 28 |
| 1008932249296231 | 559 | 1 |

For \(0<t<\sigma\), \(n_t\ge m\), so
\(10\log_2 n_t+\delta t>10\log_2m\).
At each displayed \(\sigma\), exact integer comparison gives
\(2^{19\sigma}>m^{10}3^{10\sigma}\).
Because \(2^{19}>3^{10}\), for every \(t\ge\sigma\) positivity
\(n_t\ge1\) gives
\[
n_t^{10}2^{19t}\ge2^{19t}>m^{10}3^{10t}.
\]
The weighted height never drops at any time. No convergence theorem
is used for the tail. One witness suffices; all three are replayed.

This leaves intact the necessary tilted floor for a hypothetical
P16 failure in
[[theory/models_computation/annular_gluing/L5729_joint_critical_bounds/_index|L5729]].
It refutes the universal stopping interpretation, not that necessary
one-sided inequality.
