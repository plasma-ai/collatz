---
name: kim_pilanci_2026_ai_assisted_discovery_convex_relaxations_via_dual_agents
title: "Kim–Pilanci (2026): AI-Assisted Discovery of Convex Relaxations via Dual Agents"
desc: |
  Reports lower bounds for two autocorrelation constants from semidefinite
  strengthenings of convex relaxations, 0.37912 for minimum overlap, made
  rigorous by a directed-rounding weak-duality certificate (Theorem C.1); a
  possible technique for the exact certification of L83's Krasikov-Lagarias
  linear program.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-22T00:00:00Z
updated: 2026-10-07T20:53:39Z
---

# Kim–Pilanci (2026): AI-Assisted Discovery of Convex Relaxations via Dual Agents

[[_index|..]]

[[kim_pilanci_2026_ai_assisted_discovery_convex_relaxations_via_dual_agents/kim_pilanci_2026_ai_assisted_discovery_convex_relaxations_via_dual_agents.pdf|kim_pilanci_2026_ai_assisted_discovery_convex_relaxations_via_dual_agents.pdf]]: ...

***

[Full paper in Markdown](kim_pilanci_2026_ai_assisted_discovery_convex_relaxations_via_dual_agents.md).
The arXiv record (https://arxiv.org/abs/2606.31182, read 2026-10-02) names the
Creative Commons Attribution 4.0 license.

Sungyoon Kim, Mert Pilanci, "AI-Assisted Discovery of Convex Relaxations via
Dual Agents," arXiv:2606.31182 (2026). The held PDF is arXiv:2606.31182v1 (30
June 2026).

## Overview

The paper seeks stronger universal lower bounds for two nonconvex
autocorrelation constants, defined in (1) and (3). Its principal reported result
for minimum overlap is $C_{6.5}\geq0.37912$, improving the cited bound
$0.379005$ (§4.2, Table 1); it also reports $C_{6.2}\geq1.2937$ (§4.2, Table 2).
These are lower bounds, not determinations of either sharp constant.

The method encodes every admissible function as a feasible point of a convex
relaxation, so the relaxation optimum lies below the original infimum ((5)–(7),
§2.2). For $C_{6.5}$, Algorithm 1 augments White’s cited program with
$T_f\succeq0$ and $I-T_f\succeq0$; Proposition A.1 proves these necessary
conditions using nonnegativity of $f$ and its complement ((15)–(16)). A
subdivision of parameter boxes supplies local bounds whose minimum covers the
admissible range (§4.1; Appendix E, Table 3 and Figure 4). For $C_{6.2}$,
Algorithm 2 and Definition B.9 give a new semidefinite relaxation; Lemmas
B.1–B.6 and B.8 establish its constituent conditions, and Theorem B.10 proves
its validity. A coding agent proposed constraints, a theory agent checked them and
sought counterexamples, and a human reviewed the final programs (§3.3, §4.3).

The reported numerical bounds use conic duality ((11)–(14)). Theorem C.1 gives a
directed-rounding lower bound that charges dual residual and data error against
a primal norm bound; Theorems C.2–C.3 and Algorithm 3 address that norm and
dual-cone membership. Constraint validity rests on the paper’s mathematical
arguments and human review, not formal verification (§3.3). For reuse, the
normalization of the Toeplitz matrix in (15) should be checked against the
quadratic-form identity printed in Proposition A.1; the retained text does not
reconcile them.

## The minimum overlap constant

Let $m(n)$ be the minimum, over balanced partitions
$\{1,\ldots,2n\}=A\sqcup B$, of $\max_d|\{(a,b)\in A\times B:a-b=d\}|$. The
paper identifies its function-space constant $C_{6.5}$—the infimum of
$\sup_{x\in[-2,2]}\int_{-1}^{1}f(t)g(x+t)\,dt$ subject to $0\leq f,g\leq1$,
$f+g=1$, and $\int f=1$ ((3), (8))—with $\lim_n m(n)/n$ (§4.2). That
discrete-to-continuous identification is cited background here, not proved in
this paper.

Conditional on that identification, the reported certificate gives
$\liminf_n m(n)/n\geq0.37912$ (§4.2). The reusable step is to impose the
complementary Toeplitz PSD constraints ((15)–(16), Proposition A.1) in White’s
relaxation, then certify every box in the parameter cover by the dual procedure
of Theorem C.1. The printed normalization of (15) merits checking before
transferring those constraints into another formulation. The paper neither
determines the limiting constant nor closes the gap to its cited upper bound
$0.38087131058$ ((4)); its contribution is the improved reported lower bound.

## Bears on

**Bears on.** A possible technique, not a consumed result. The open door
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact LP certification of L83's x^0.84 floor]]
asks for an exact certificate for the
[[krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias]]
linear program at k = 11, whose printed data are numeric only, so that part (c)
of [[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]]
loses its numeric-LP qualification. Theorem C.1 (Appendix C.2) turns a
numerical solver output into a rigorous bound: for a dual point verified in the
dual cone, it subtracts from the dual objective the dual residual and the
elementwise data errors, charged against an a priori bound on the primal
optimizer's 1-norm, all evaluated with directed rounding. That bookkeeping is a
template for certifying the program without an exact solve. The theorem
certifies a one-sided bound on an optimal value, the side weak duality gives; it
does not produce a feasible point, which is the hypothesis of the
Krasikov-Lagarias Theorem 2.2 that the door must meet, and the a priori norm
bound must be proved separately for each program (Theorems C.2–C.3 do so only
for the paper's two programs). The paper says nothing about the
Krasikov-Lagarias program, and no claim or lead cites it.
