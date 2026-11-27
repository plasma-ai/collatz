---
name: theory/models_computation/annular_gluing/L9283_coupled_net_reserve
title: "Compatible centers with a settled net reserve"
desc: "An original-anchored net reserve lifts to compatible positive odd centers with matched liabilities and conditionally pays the exact annular debit."
tags: []
sources: []
id: L9283
statement: "Let m be a positive odd integer, n_t its odd 3n+1 orbit stopped on first reaching 1, A_t its cumulative valuation, x_t=2^A_t/3^t, S_t=x_t*n_t, and j(n)=floor(log2 n). Suppose integers H_t satisfy H_t>=S_t+x_t and H_t-H_(t+1)>=1+8(j(n_(t+1))-j(n_t)) on a prefix. Then H_t has a representation by positive odd original-compatible comparison centers and nonnegative integer liabilities, with every exchange matched exactly and every liability payable from comparison-center mass. The potential V_t=8j(n_t)+H_t decreases by at least one. On finite charts and climbs the correction P(V)-beta, where P(v)=v+2^(floor(v/8)+1)-2 and beta is L5000's escrow, is nonnegative and pays d=tau+beta(E)-beta. If the hypotheses hold on all prefixes with finite H_0, the orbit reaches 1 and t+8j(n_t)<8j(m)+H_0. Existence of such a finite H_0 for each m is equivalent to every positive integer reaching 1."
status: proved
tier: 0
depends_on: [L5000]
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Compatible centers with a settled net reserve

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_proof|_proof]]: Exact center compatibility, integer liability settlement, annular debit payment, and the whole-orbit conditional consumer.

[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/evidence/_index|evidence/]]: Reconstruct the joint reserve and controls from exact retained inputs.

***

## Statement and significance

The statement is conditional on a **net solvency inequality**. Increasing a
compatible center's gross size does not supply that inequality. A matched
liability changes by exactly the same amount at an exchange.

The [proof](_proof.md) gives the integral construction, settlement, annular
consumer, censored-prefix bound, and finite endpoint bounds. The proposed
choice H_t=10m-t-8(j(n_t)-j(m)) has initial total bank 10m+8j(m), but its
global solvency is the open statement
[[theory/models_computation/annular_gluing/L9285_uniform_original_solvency/_index|L9285]], not a conclusion of this theorem.

**Dependency role.** [[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]] supplies beta and its exact
signed debit on the stated finite-chart and finite-climb domain. The
all-prefix conclusion is proved directly and does not assume those domains
are globally finite.

**Area frame.** [[theory/models_computation/annular_gluing/_index|The annular gluing chapter]] locates the finite escrow and its
missing return payment. The
[[research/models_computation/annular_gluing/coupled_payment/_index|coupled payment sketch]] explains the open arithmetic supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. The proof
establishes the conditional proposition; finite experiments establish only
their named witnesses and domains.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9283_coupled_net_reserve/evidence/main.py
```

The shared [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the
inputs, exact arithmetic, checked clauses, and limitations.

## Roadmap

The conditional representation and consumer are proved. The live question is
the uniform solvency supplier in L9285; representation freedom alone gives
no additional restriction on its net reserve.
