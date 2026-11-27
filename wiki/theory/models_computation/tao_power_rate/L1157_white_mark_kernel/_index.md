---
name: theory/models_computation/tao_power_rate/L1157_white_mark_kernel
title: "L1157: an exact positive kernel for white marked points"
desc: "The weighted white-point expectation has an exact conductor-lowering recurrence; a fixed-length block has norm tending to one."
tags: []
sources: []
id: "L1157"
statement: "For fixed epsilon in (0,1/100), let G_n(xi)=E[2^(-W_n)] for the actual primitive-frequency black set. Then G_N=K_N G_(N-2), G_0=G_1=1, for the positive kernel in the statement, and |Phi_n(xi,tau)|<=G_n(xi)^(epsilon^3/log 2). For every fixed k, the infinity norm of K_n K_(n-2) ... K_(n-2k+2) tends to one as n tends to infinity."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:22:05Z
---

# L1157: an exact positive kernel for white marked points

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_proof|_proof]]: The weighted white-point expectation has an exact conductor-lowering recurrence; a fixed-length block has norm tending to one.

[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/evidence/_index|evidence/]]: Independent word enumeration and recomputation of 34 retained sampled enclosures.

[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/finite_samples|finite_samples]]: Thirty-four sampled dyadic enclosures and their limited interpretation; no maximum-frequency or asymptotic assertion.

***

## Statement

For fixed $0<\epsilon<1/100$, let

$$G_n(\xi)=\mathbb E[2^{-W_n}],$$

where $W_n$ counts white marked points for the actual primitive-frequency
black set in [[theory/models_computation/tao_power_rate/notation|the paired Syracuse notation]].
Set $G_0=G_1=1$. For $N\geq2$ define

$$
(K_Nf)(\xi)=\sum_{b\geq2}(b-1)2^{-b}w_N(\xi,b)
 f(\xi2^{-b}\bmod3^{N-2}),
$$

$$w_N(\xi,b)=
2^{-\mathbf1_{\{b=3,\quad
|\operatorname{center}_{3^N}(\xi/4)|>\epsilon3^N\}}}.$$

Terminal functions at levels zero and one are constant, with no frequency
restriction needed there. Then

$$G_N=K_NG_{N-2},\qquad
|\Phi_n(\xi,\tau)|\leq G_n(\xi)^{\epsilon^3/\log2}.$$

Thus a uniform exponential bound on $G_n$ implies **(H)**.
However, for every fixed positive integer $k$,

$$\|K_nK_{n-2}\cdots K_{n-2k+2}\|_{\infty\to\infty}\longrightarrow1.$$

This rules out uniform fixed-length contraction, not exponential decay of
the complete product ending at level zero or one.

## Standing and computation

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_proof|proof]]
derives the kernel, the fixed-block obstruction, and an integer dynamic
program with an exact negative-binomial tail enclosure.
The unconditional uniform exponential estimate for $G_n$ remains open.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1157_white_mark_kernel/evidence/main.py

The full check compares the dynamic program with exhaustive word enumeration
on 20 small instances, then recomputes 34 retained dyadic enclosures.
Quick mode checks the 20 enumerations and six samples at level 40.
All probability decisions are exact integer arithmetic. The
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/finite_samples|finite sample account]]
states the coverage and its limits. No independent review or Lean proof is retained.

## Roadmap

The kernel identity and fixed-block obstruction have no remaining proof
obligation at author standing. A stochastic supersolution controlling the
complete product uniformly in its full frequency remains open.
The [[research/models_computation/tao_power_rate/_index|research sketch]]
explains why this replacement retains useful probability information.
