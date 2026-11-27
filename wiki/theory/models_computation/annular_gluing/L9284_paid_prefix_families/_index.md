---
name: theory/models_computation/annular_gluing/L9284_paid_prefix_families
title: "Original-bank payment on explicit prefix families"
desc: "A fixed 10m net bank pays a linear censored first-excursion window, renewed bursts, literal 112 repeats, and all twice-repeated mixed 12/21 periods."
tags: []
sources: []
id: L9284
statement: "For the odd 3n+1 orbit from one positive odd m, set R_t=t+8(j(n_t)-j(m))+2^A_t*(n_t+1)/3^t. Then R_t<=10m in each of these domains: (i) every prefix t<=floor(7m/5) with n_s>=m for all s<=t; (ii) every prefix through 6k+2 when m=(2^(6k+2)-13)/9, k>=1; (iii) every prefix of a realized word (112)^r, r>=1; (iv) every prefix of a realized word u^k, where u is any nonempty word of valuation blocks 12 and 21 and k>=2. In (iii) and (iv), m is any positive odd integer realizing the entire specified word. Each such domain is paid by L9283 with H_t=10m-t-8(j(n_t)-j(m)), without resetting m."
status: proved
tier: 0
depends_on: [L9283]
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Original-bank payment on explicit prefix families

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_proof|_proof]]: Parameterized joint inequalities for the linear window, renewed-burst and 112 families, and repeated mixed periods.

[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/evidence/_index|evidence/]]: Reconstruct the parameterized prefix families from exact retained inputs.

***

## Scope

The four quantified prefix domains in the statement are proved in the
[argument](_proof.md). The first does not assert that a descent occurs by
floor(7m/5). The other three stop at the stated word boundary. Arbitrary
later exchanges remain outside this theorem.

**Dependency role.** [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] converts the displayed
solvency inequality into compatible integer centers, settled liabilities,
unit payment, and the finite-chart signed-debit consumer.

**Area frame.** [[theory/models_computation/annular_gluing/_index|The annular gluing chapter]] explains why repeated return
deficits need a common original bank. The
[[research/models_computation/annular_gluing/coupled_payment/_index|coupled payment sketch]] retains the missing all-prefix supplier.

## Standing and verification

Author-recorded, tier 0. The parameterized conclusions rest on the written
proofs; finite tests check their ingredients. No independent review or Lean
warrant is claimed. The 19 small originals in part (i) are checked exactly
by the retained entry point.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9284_paid_prefix_families/evidence/main.py
```

Its [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|coverage specification]] distinguishes
parameter samples, the small exhaustive exception set, and open extensions.

## Roadmap

The stated prefix families are paid. Arbitrary switching of 12/21 blocks
still needs the source-survival bound described in the coupled payment
sketch, and interrupted families need a charge in the same original
coordinates. Neither extension is included in this claim.
