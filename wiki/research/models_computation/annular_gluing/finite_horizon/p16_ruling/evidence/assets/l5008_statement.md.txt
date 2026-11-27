---
name: theory/models_computation/annular_gluing/L5008_shifted_window_descent
title: "Rank descent in the fixed shifted window"
desc: "An open finite-window rank inequality sufficient for Collatz, with an explicit conditional polynomial stopping-time bound."
tags: []
sources: []
id: L5008
statement: "For every positive odd integer n>1, with c=8 and the finite valuation horizons of L5007, put lambda_8(n)=10 Lambda_8(n) and R_8(n)=n^10 2^lambda_8(n). There exists an integer ell with 1<=ell<=1+J_8(Sn) such that R_8(S^ell n)<R_8(n)."
status: open
depends_on: [L5007]
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# Rank descent in the fixed shifted window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5008_shifted_window_descent/conditional_bound|conditional_bound]]: Finite integer address counting gives a polynomial stopping-time and cumulative-cost bound if the fixed-window inequality holds.

[[theory/models_computation/annular_gluing/L5008_shifted_window_descent/evidence/_index|evidence/]]: Re-runnable finite checks for L5008, delegated to the self-contained finite-horizon implementation.

***

## Statement and standing

Let \(\lambda_c(n)=10\Lambda_c(n)\) and \(R_c(n)=n^{10}2^{\lambda_c(n)}\),
using [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's finite horizons and defect]].
Then \(R_c(n)\) is a positive integer at least \(n^{10}\).
Define \(F_c(n)=\min_{0\le s\le J_c(n)}R_c(S^s n)\).
The open assertion is

\[
(P_8)\qquad F_8(Sn)<R_8(n)\quad\hbox{for every positive odd }n>1.
\]

Every rank in the minimum uses that point's own horizon. The resulting
extra future addresses are part of the predicate, not omitted costs.
There is no assigned tier and no proof of the universal assertion.

The stronger endpoint supplier \(Q_8\) asks, whenever \(X_8(n)>0\), for

\[
R_8(S^{T_8(n)}n)<R_8(n),\qquad T_c(n)=1+J_c(Sn).
\]

L5007 gives immediate strict rank descent when \(X_8(n)=0\), so \(Q_8\)
would imply \(P_8\). No converse is asserted. The
[conditional bound](conditional_bound.md) proves that \(P_8\) would imply
Collatz and an explicit polynomial bound on the total unpaid cost. It
does not supply \(P_8\), nor show it to be strictly weaker than Collatz.

## Finite checks and controls

Both predicates pass the 5412 positive-defect states in the 832482-state
orbit forest of all odd starts below \(2^{20}\), together with the named
families and large witnesses documented in the evidence. These are finite
checks. At \(c=1\) the same rank proposal fails at 9, despite its convergence:
the shifted window is \(7,11,17\), and all three ranks exceed \(R_1(9)\).
The exact values and the four integer and two rational controls are in
[[research/models_computation/annular_gluing/finite_horizon/rational_controls|the control analysis]].

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5008_shifted_window_descent/evidence/main.py
```

The [[research/models_computation/annular_gluing/finite_horizon/evidence/_index|evidence scope]]
distinguishes exact finite tests from the open universal supplier.

## Roadmap

- [ ] Prove or refute \(P_8\) on actual positive odd integers.
- [ ] Determine whether the stronger endpoint supplier \(Q_8\) holds.

The [[research/models_computation/annular_gluing/finite_horizon/_index|coupled-window sketch]]
retains the original integer and both horizons in its proposed arithmetic attack.
