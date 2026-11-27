---
name: theory/g0_cycles/L10602_integral_clock_relaxation
desc: "Integral clock and forcing coordinates do not replace individual powers of two: an ordinary multiplier-five control has no admitted strict-rank binary rounding."
tags: []
sources: []
id: L10602
statement: |
  Let m>=3 and b be odd integers, e a positive cyclic word of length K,
  A=sum e, D=2^A-m^K, Lr_i=2^e_i r_(i+1)-m r_i,
  G=bL^(-1), S_i=sum_(j<i)e_j, and W_i=m^(K-1-i)2^S_i.
  Let h>=0 be integer with e+Delta h>=1, and let
  y_i=(G2^h)_i/2^h_i be a positive literal rational target of
  odd reduced conductor c>1. Choose s with 2^(s-1)<c<2^s and set
  p=h+s, q=2^p, z_i=2(1-c/2^s), q'=q(1-z/2), r'=Gq'.
  Then 0<z_i<1, both q' and r' are integral, Lr'=bq',
  and D divides b sum_i W_i q'_i. The decoded ratios are still y,
  of conductor c. In particular, for the ordinary 5x+1 source
  e=(1,3,3), x=(17,43,27), the choice p=(2,3,2) and z=(1/2)^3
  gives q'=(3,6,3), r'=(61,154,97), and the closed target
  y=(61,77,97)/3 with word (2,2,3) and maximum 97/3<43.
  All eight binary corners satisfy the positive-edge condition, but
  only 010 and 101 satisfy ordinary admission; both give the original
  source class with maximum 43. Thus integral continuous clock data,
  full-determinant divisibility and strict rank do not guarantee an
  admitted strict-rank binary rounding.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10602_integral_clock_relaxation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10602_integral_clock_relaxation/_proof|_proof]]: Integral clock and forcing coordinates do not replace individual powers of two: an ordinary multiplier-five control has no admitted strict-rank binary rounding.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.



The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
