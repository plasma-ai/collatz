---
name: theory/g1_tower/L10449_cofinal_kernel_evaluation_rank
title: Cofinal full evaluation rank of rectangular source kernels
desc: Nonrationality supplies two independent evaluated pairs at infinitely many orders, with no coefficient-height conclusion.
id: L10449
statement: |
  Let F be a nonrational formal power series with rational coefficients,
  let q be a nonzero rational,
  let 0<rho<1, and fix epsilon in {0,1}. Put m=floor(rho n) and
  K_n={Q in Q[z]: deg Q<=n-epsilon, [z^k]QF=0 for n<k<=n+m}.
  For Q in K_n put P=[QF]_{<=n}. At infinitely many n the linear map
  Q -> (P(q),Q(q)) from K_n to Q^2 has rank two. Clearing denominators
  gives integral representatives, also after any nonzero rational
  diagonal weighting of the coefficient columns. No height bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:40:00Z
updated: 2026-10-28T20:51:41Z
---

# Cofinal full evaluation rank of rectangular source kernels

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_proof|_proof]]: Exact row-space duality and a consecutive-order uniqueness argument, including the missing-column and pole cases.

***

The [[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_proof|proof]]
includes the case in which every denominator vanishes at the evaluation
point. Rank two is asserted cofinally, not at every order. In particular,
for any fixed rational $C$, some integral kernel vector has
$P(q)+CQ(q)\ne0$ at each of these orders. Its size is uncontrolled.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|source application]]
uses the infinitely many nonzero coefficients and arbitrarily long zero
gaps of a complete H1 word to prove nonrationality. It combines this
theorem with a separate price estimate, without identifying rank with
affordable arithmetic escape. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/_index|exact finite evidence]]
checks the dual identities, including a rational pole control. Standing
is author-recorded, tier 0.

## Roadmap

The remaining source problem is the cost of a vector transverse to a fixed
integer-root direction. A full-rank image need not have two short independent
directions. This theorem alone excludes no ordinary integer source.
