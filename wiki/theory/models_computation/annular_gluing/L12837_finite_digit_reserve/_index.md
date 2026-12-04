---
name: theory/models_computation/annular_gluing/L12837_finite_digit_reserve
title: "Fixed digit-window reserves for the native 9/8 map"
desc: "Exact rational duals refute unit descent from fixed nonnegative digit windows of widths one through three, even with free phase and leading-digit terms."
tags: []
sources: []
id: "L12837"
statement: "There exist w in {1,2,3}, real weights a_v>=0 for all base-eight words v of length w, real phase weights b_0,b_7 and real leading-digit weights c_1,...,c_7 such that V(y)=sum_v a_v C_v(y)+b_(y mod 8)+c_(lead(y)) satisfies V(y)-V((9y+e)/8)>=1 for every positive integer y with y mod 8 in {0,7}, e=1 exactly when y mod 8=7, and ((9y+e)/8) mod 8 in {0,7}. Here C_v counts consecutive windows in the least-significant-first base-eight expansion of y padded with w-1 zeros at each end, and lead(y) is the nonzero most significant digit."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:02:02Z
---

# Fixed digit-window reserves for the native 9/8 map

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12837_finite_digit_reserve/_refutation|_refutation]]: Exact author-recorded argument, controls and limitations.

***

There exist w in {1,2,3}, real weights a_v>=0 for all base-eight words v of length w, real phase weights b_0,b_7 and real leading-digit weights c_1,...,c_7 such that V(y)=sum_v a_v C_v(y)+b_(y mod 8)+c_(lead(y)) satisfies V(y)-V((9y+e)/8)>=1 for every positive integer y with y mod 8 in {0,7}, e=1 exactly when y mod 8=7, and ((9y+e)/8) mod 8 in {0,7}. Here C_v counts consecutive windows in the least-significant-first base-eight expansion of y padded with w-1 zeros at each end, and lead(y) is the nonzero most significant digit.

## Standing and evidence

The [refutation](_refutation.md) is author-recorded, tier 0. No independent
review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/_index|The exact executable evidence]]
checks the retained finite witnesses; general deductions rely on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/_index|The native-source and original-bank applications]]
retain their separate open obligations.
