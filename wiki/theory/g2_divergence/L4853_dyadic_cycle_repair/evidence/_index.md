---
name: theory/g2_divergence/L4853_dyadic_cycle_repair/evidence
title: Dyadic transitions and paid escape checks
desc: Exact replay of nine identities, four acquisitions, 192 ordinary paths and the first burst repair.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:59:53Z
---

# Dyadic transitions and paid escape checks

[[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|..]]

[[theory/g2_divergence/L4853_dyadic_cycle_repair/evidence/main.py|main.py]]: ...

***

Run `main.py` by the command on
[[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|the claim card]].
Full and quick modes run the same exact, small check. Required inputs are
the words and fractions in the program; only Python and the repository
Checker are used. There is no search certificate or cached success.

The 192 finite pairs use common-one lengths 0,1,17,63, common-zero lengths
0,1,19,71, cycle counts 0,1,11 and all four original entries. Every path
visits all three centers and uses unequal zero gaps on the same source.
All fixed edges are verified by coefficient equality and literal replay.
The expanded bank has 69 states and slopes from 17/2592 to 459/32.

The escape test uses r=1,2,5,17,64,257, independently replaying both paid
outputs on each source. Explicit convergent inputs are also constructed
for r=1,2; their zero tails have lengths 8828 and 586196. The input's
known zero tail certifies the full depth bound, without inferring it from
a truncated future. Exact signed and quinary residuals check failure of
the unchanged Q-loop identity.

All 24 checks pass, including under optimized Python. Finite replay supplies
no infinite positive realization or occurrence theorem. The proof carries
the conditional infinite conclusion and its stated L4553 dependency.
