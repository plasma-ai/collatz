---
name: theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns
title: "Quadratic payment for repeated contracting words"
desc: "A carried quadratic interaction pays arbitrary finite concatenations of nonfixed repeated mildly contracting words, and their finite-core tails."
tags: []
sources: []
id: L9287
statement: "Let w be a positive valuation word of length T>=1, total A and affine carry C, with alpha=3^T, b=2^A and 1<b/alpha<=2. If a positive odd integer p realizes w^k, k>=2, and (b-alpha)p!=C, let q be its endpoint and D=kT. For every lambda>0 with S=lambda*p>=3, p-q>=2*k*alpha^(k-1)>=2D, lambda*(p^2-(b/alpha)^k*q^2)>=S*(p-q)/2>=S*D, and every internal prefix (s,n_s,B_s) obeys s+8(j(n_s)-j(p))+lambda*2^B_s*(n_s+1)/3^s<=lambda*p^2, where j(n)=floor(log2 n). Consequently a prefix starting at time zero of one actual positive odd original m, formed by a nonempty finite concatenation of such blocks, is funded by H_t=m^2-t-8(j(n_t)-j(m)); if its endpoint is an odd integer from 3 through 63, its complete tail to 1 is funded by that same bank."
status: proved
tier: 0
depends_on: [L9283]
created: 2026-10-28T05:15:58Z
updated: 2026-10-28T05:27:32Z
---

# Quadratic payment for repeated contracting words

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/_proof|_proof]]: Positive odd source separation proves quadratic transport and interior payment, with an exact finite-core tail.

[[theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/evidence/_index|evidence/]]: Reconstruct the exact inputs and checks supporting L9287, with finite coverage distinguished from the written argument.

***

## Scope

The repetition and nonfixed-source hypotheses are essential. This proves payment on a specified class of paths, not coverage of every orbit. Different periods and repetition counts may occur in successive blocks.

**Dependency role.** [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] converts the displayed fixed-bank solvency into compatible positive odd centers, matched liabilities, and the finite-chart signed-debit consumer.

The complete [argument](_proof.md) states the hypotheses and limits.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]] explains the connection to the original-bank supplier.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is claimed.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] gives the exact finite ranges, dependencies, arithmetic model, and limitations.

## Roadmap

The stated domains are paid. Covering arbitrary fresh and expanding returns remains open; the fresh quadratic extension is refuted by [[theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/_index|L9294]].
