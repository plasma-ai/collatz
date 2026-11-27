---
name: theory/g1_tower/L8897_critical_quadratic_image
title: "Paid quadratic images for complete critical-growth words"
desc: "A clipped bivariate count supplies a nonzero polynomial image of degree at most two with positive paid margin, while leaving its value at the original bank uncontrolled."
tags: []
sources: []
id: L8897
statement: |
  Let d_j,g_j be positive integers, S_j=sum_(i<j)d_i and
  G_j=sum_(i<j)g_i, with G_j<=log_2(3/2)S_j+o(S_j). Put q=2/3,
  f(X)=1+sum_(j>=1)2^G_(j-1)(2^g_(j-1)-1)X^S_j, and
  F(X,Y)=1+sum_(j>=1)X^S_j(Y^G_j-Y^G_(j-1)). For every sufficiently
  large integer L, let N=floor(11L/4). There is a nonzero integral
  P(X,Y,Z) with degrees in X,Y at most L, Z-degree at most two,
  coefficient height at most L^70, and P(X,Y,F) of total order at least
  N+1. Remove the maximal common (Y-2)^t factor, specialize Y=2,
  and remove the maximal common (3X-2)^s factor to obtain Q(X,Z).
  Then Q is integral, deg_X Q<=ell=L-s, V(Z)=3^ell Q(q,Z) is nonzero,
  and v_2(V(f(q)))>=T=N+1-s, with v_2(0)=infinity. Its literal cost
  W=sum_(k,a)|Q_(k,a)|2^a3^(ell-a) satisfies
  T-log_2 W>=(3/20)L-O(log L), with a word-dependent starting scale.
  This conclusion does not assert V(f(q))!=0 or exclude any integer root.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:22:16Z
---

# Paid quadratic images for complete critical-growth words

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8897_critical_quadratic_image/_proof|_proof]]: A clipped bivariate count supplies a nonzero polynomial image of degree at most two with positive paid margin, while leaving its value at the original bank uncontrolled.

***

A clipped bivariate count supplies a nonzero polynomial image of degree at most two with positive paid margin, while leaving its value at the original bank uncontrolled.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
proof is claimed. The [proof](_proof.md) states the complete argument.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/specialized_arithmetic|complete-word specialization argument]]
for its exact role and the remaining original-bank escape gap. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] checks finite witnesses and
controls; it does not establish infinite quantifiers by extrapolation.

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining gap at its author-recorded standing.
Cofinal escape from the original integer bank remains a separate open input.
