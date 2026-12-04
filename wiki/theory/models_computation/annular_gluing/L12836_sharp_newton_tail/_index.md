---
name: theory/models_computation/annular_gluing/L12836_sharp_newton_tail
title: "Sharp binary Newton-tail bound"
desc: "An exact binomial-tail norm and a positive integer counterexample to source-scale rounding."
tags: []
sources: []
id: "L12836"
statement: "Let e_i be any infinite binary sequence, r_n=(1/9) sum_(i>=0) e_(n+i)(8/9)^i and Delta r_n=r_(n+1)-r_n. For every integer K>=1, the maximum of |Delta^K r_0| over binary sequences is (2^(K-1)+8/9^K)/17. It is less than 1 exactly for 1<=K<=5. For the legal native path 198535,223352,251271,282680,318015,357767,402488 under 8y_next=9y+e, Delta^6 y_0=-1 and y_0+1<8^6. For every binary continuation of this prefix, xi=y_0+r_0 satisfies 0<xi/8^6<1 and Delta^6 r_0=1+xi/8^6>1."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:02:02Z
---

# Sharp binary Newton-tail bound

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12836_sharp_newton_tail/_proof|_proof]]: Exact author-recorded argument, controls and limitations.

***

Let e_i be any infinite binary sequence, r_n=(1/9) sum_(i>=0) e_(n+i)(8/9)^i and Delta r_n=r_(n+1)-r_n. For every integer K>=1, the maximum of |Delta^K r_0| over binary sequences is (2^(K-1)+8/9^K)/17. It is less than 1 exactly for 1<=K<=5. For the legal native path 198535,223352,251271,282680,318015,357767,402488 under 8y_next=9y+e, Delta^6 y_0=-1 and y_0+1<8^6. For every binary continuation of this prefix, xi=y_0+r_0 satisfies 0<xi/8^6<1 and Delta^6 r_0=1+xi/8^6>1.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/_index|The exact executable evidence]]
checks the retained finite witnesses; general deductions rely on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/_index|The native-source and original-bank applications]]
retain their separate open obligations.
