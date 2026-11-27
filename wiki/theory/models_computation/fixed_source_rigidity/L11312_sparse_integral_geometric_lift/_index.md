---
name: theory/models_computation/fixed_source_rigidity/L11312_sparse_integral_geometric_lift
title: "L11312: an eventual integral separator on a supplied sparse support"
desc: "A specified sparse nonroot direction has an integral lift and an explicit eventual guard; sparse acquisition and general dense height remain separate."
tags: []
sources: []
id: "L11312"
statement: "Let p/q>1 be reduced with q>=2 and let H be a binary contact matrix. If ker_Q H^t contains a row with at most s nonzero coordinates and nonzero evaluation at p/q, it contains a primitive integer row mu on no more coordinates with ||mu||_1<=C_s=max(1,max_{2<=t<=s}t ceil(t^(t/2)/2^(t-1))). Put a=min{j>=1:(p/q)^j>=p}, t0=min{j>=0:(p/q)^j>=2C_s}, G_s=t0 sum_{j=0}^{s-2}a^j, and K_s=aG_s+t0. For every k>=K_s, |sum mu_j(p/q)^j|>=(q/p)^k||mu||_pm. If q is a power of two and the k contacts and their endpoints belong to one positive ordinary native path, the row is useful. At original y0=(a0 n+b0)/h, shift m and degree bound R, its full original contradictory-price condition is [odd(h)/odd(g)]C_s(y0+1)(p/q)^(m+R)<=q^k, where g is the complete original affine gcd. Consequently cofinally supplied such supports at R<=2k and fixed m exclude native survival when q^3>p^2 and s is bounded; the same conditional conclusion holds when s<=(1-eta)log(k)/log(a) for fixed 0<eta<1."
status: "proved"
tier: 0
depends_on: ["L11310"]
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11312: an eventual integral separator on a supplied sparse support

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11312_sparse_integral_geometric_lift/_proof|_proof]]: Complete author argument, with the original-source and finite-scope limitations retained.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

A specified sparse nonroot direction has an integral lift and an explicit eventual guard; sparse acquisition and general dense height remain separate.

Read [[theory/models_computation/fixed_source_rigidity/L11312_sparse_integral_geometric_lift/_proof|the complete argument]]. The
[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/_index|source-sensitive acquisition sketch]] distinguishes
this proposition from the remaining original-source rigidity problem.

**Dependency role.** [[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_index|L11310]] supplies the finite nonvanishing guard and complete original price.

## Roadmap

The stated proposition is complete. Its finite controls are replayed by
the [[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/_index|focused evidence]], whose finite scope
does not certify an unbounded acquisition statement. The general useful-row
supplier, uniform shifts and transfers to other orbit classes remain open.

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/main.py
