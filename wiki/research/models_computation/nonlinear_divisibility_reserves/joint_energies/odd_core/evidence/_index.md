---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence
title: "Exact evidence for odd-core reserves"
desc: "Solver-free integer and rational replay of the exact coefficient lists, 334 core transitions, all packet edges and native control cycles."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Exact evidence for odd-core reserves

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py
```

The default and `--quick` execute the same complete finite test, taking
a few seconds. `python -O` retains every obligation check. The only
dependencies are the repository environment, Python integers/Fraction,
the complete terminal-machine input tables under L9883, and the packet
in the parent joint-energy evidence assets. No optimizer or network is
used. The evaluator resolves all inputs relative to its file.

`assets/candidate.json` is the exact rational formula, chosen by a finite
linear optimization and subsequently evaluated exactly. `assets/tests.json`
contains the 334 core transitions, 216 native source integers and named
rank values. These same inputs participated in construction. The checker
recomputes every transition and intermediate parity, positive-unit and
halt guard, verifies all 191 packet edges, and replays four signed/quinary
cycles. `assets/prototypes.json` retains both failed coefficient lists,
their fit edges, 39 targeted failures each, and the paired creation
holdouts. Their original-integer counterexamples are recomputed.
`assets/global_failure.json` retains the 541->203 failure of the signed
list, its full native path, terminal states and 32 declared creation
inputs. All are recomputed, including the five creation failures and
the absence of an earlier failure between 513 and 539. This proves
[[theory/models_computation/L9924_paired_reserve_counterexample/_index|the global counterexample]],
without changing L9917's finite assertion.

The mathematical owners are
[[theory/models_computation/L9916_odd_core_rank_normalization/_index|L9916 for the all-height normalization]]
and [[theory/models_computation/L9917_paired_odd_core_finite_reserve/_index|L9917 for the natural formula and exact finite payment]].
The global lower bound is a symbolic positive-part argument. The finite
test proves no all-input creation/switching inequality, asymptotic claim,
independent review, or conjecture solution. Cached success output is not
an input. All required data remain under these ordinary corpus paths.
