---
name: theory/g2_divergence/native_remainder/L9146_concave_budget_facets
title: L9146 Exact facets of a concave clock budget
desc: A finite maximum of endpoint, secant, origin, and curvature inequalities gives the least uniform error of a concave slope-constrained clock.
tags: []
sources: []
id: L9146
statement: |
  Let 0<U_1<...<U_m, let V_i be real numbers, and let 0<a<=b. Among
  concave f:[0,infinity)->R with f(0)=0 and all secant slopes in [a,b],
  the least B>=0 such that |f(U_i)-V_i|<=B for all i equals the maximum
  of zero, aU_i-V_i, V_i-bU_i, (V_i-aU_i-V_j+aU_j)/2 for i<j,
  (U_i V_j-U_j V_i)/(U_i+U_j) for i<j, and
  ((U_k-U_j)V_i+(U_j-U_i)V_k-(U_k-U_i)V_j)/(2(U_k-U_i)) for i<j<k.
  Empty classes of constraints contribute no term.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9146 Exact facets of a concave clock budget

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9146_concave_budget_facets/_proof|_proof]]: Subtract the lower slope and take the least nondecreasing concave majorant; its three supporting-piece types yield the exact constraints.

***

The [[theory/g2_divergence/native_remainder/L9146_concave_budget_facets/_proof|proof]]
is a finite concave-envelope argument. It isolates the arithmetic prices
needed by the open
[[theory/g2_divergence/native_remainder/L9142_concave_height_budget/_index|original-height supplier]].

**Standing.** Author-recorded, tier 0, without independent review.
The [[research/g2_native_remainder/height_suppliers/evidence/_index|exact evidence]]
compares a cutting-plane hull algorithm with a separate cubic enumeration
of this formula on 180 rational inputs. It also replays the active facets
of 24 specified ordinary 300-block sources. Those checks do not prove
an original-height bound for unexamined words.

## Roadmap

The finite formula has a complete author proof. Its use toward L528
requires bounding these facets from the joint ordinary source and
remainder arithmetic; their mere computability supplies no such bound.
