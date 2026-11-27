---
name: theory/models_computation/L5214_cyclic_gap_lattice
title: "L5214: the exact cyclic integer gap lattice"
desc: "Source-relative seam variables are an integer translation of one cyclic affine system, whose Smith quotient is the odd output divisor."
tags: []
sources: []
id: L5214
statement: "Fix a nonempty binary output word for T_{m,s}, with positive odd m and odd s, partitioned into r>=1 affine blocks (A_i x+B_i)/Q_i; identity blocks are allowed. Let D=product Q_i-product A_i be nonzero, and let n_i be arbitrary cyclic integer source origins. The equations Q_i g_(i+1)-A_i g_i=Q_i n_(i+1)-A_i n_i-B_i are carried by the integer translation x_i=n_i-g_i to Q_i x_(i+1)-A_i x_i=B_i. Their matrix has Smith factors 1,...,1,abs(D), and their composed equation is D g_0=D n_0-B_out. Integer cyclic phases therefore exist exactly when D divides B_out; positivity and all height bounds are additional conditions. For a positive integer 3x+s source cycle with displayed word PUS of positive excess, replacing balanced U by balanced V gives fixed input n+A_S Q_P(A_V u+B_V-Q_V v)/D_new, where n is the source input and u,v are the original U endpoints. Balance here means zero total weight for 2e-1. If the replacement is nontrivial and integral, its endpoint residual is a nonzero multiple of D_new."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:43:36Z
---

# L5214: the exact cyclic integer gap lattice

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5214_cyclic_gap_lattice/_proof|_proof]]: Source-relative seam variables are an integer translation of one cyclic affine system, whose Smith quotient is the odd output divisor.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) keeps
all source-dependent block choices and phase bounds. It is a fixed-schedule
elimination, not a theorem limiting arithmetic transmission between different
chosen words.

[[theory/models_computation/L5210_seam_lattice_height_region/_index|The parity progression and complete phase intervals]]
remain the exact inequalities to impose alongside cyclic closure.
[[research/models_computation/finite_binary_carry_surgery/cyclic_returns|The coupled-return tests]]
give a changed-type source-endpoint calculation with coprime raw divisors,
and complete counterexamples to local sign bracketing, including literal +1.

## Verification

The written determinant and minors prove the general lattice assertion.
Finite word systems and all displayed arithmetic are checked by

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

Choosing the schedule from the complete unit source so that its odd
congruence and every phase cap hold remains open.
