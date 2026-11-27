---
name: theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/evidence
title: "Exact illustrations of the partial-conductor model"
desc: "Symbolic parameter inequalities and four individually maximal integer corners with incompatible higher digits."
tags: []
sources: []
created: "2026-10-24T13:14:20Z"
updated: 2026-10-24T13:14:24Z
---

# Exact illustrations of the partial-conductor model

[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_index|..]]

[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/evidence/main.py|main.py]]: ...

***

The parameter checks use t=2,4,8,16,32,64 without constructing enormous powers. The integer corner checks use n=20000,L=200,M=20,T=2000 and indices 0,1,2,35. They verify common conductor 2000 and incompatible conductor 2001, as well as separate maximality and size bounds. Quick mode uses the two endpoint t values and the first two corners. This does not check an actual-frequency counterexample or replace the asymptotic proof. Runtime is a few seconds.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/evidence/main.py

All failures produce a nonzero exit, including under optimized Python. These are author checks, not independent review.
