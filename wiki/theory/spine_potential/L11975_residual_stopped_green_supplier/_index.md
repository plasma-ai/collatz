---
name: theory/spine_potential/L11975_residual_stopped_green_supplier
desc: "The all-band paid stopped capacity of the residual odd class is the remaining sufficient input for nondivergence."
tags: []
sources: []
id: L11975
statement: |
  At q=1/4 define R={odd x:3^N v=3 mod4}, where
  N=v2(x+1),v=(x+1)/2^N, and beta_K^R=2^(-K)1_(B_K intersect R).
  There exists a finite theta>=1 such that for every K>8
  there are a finite integer H_K>=1 and a finite list of
  nonnegative a_i, bands J_i, and clock functions tau_i:B_J_i->{0,...,H_K-1}
  with P_q^H_K beta_K^R<=sum_i a_i R(J_i,tau_i),
  W_K=<beta_K^R,H_H_K><=128 theta^K,
  0<=C(J_i,tau_i)<=400 theta^J_i, and
  W_K+sum_i a_i[400 theta^J_i-C(J_i,tau_i)]<=128 theta^K.
  R(J,tau),C(J,tau) are the fully priced stopped laws of L11971.
  No residual source is renormalized or omitted.
status: open
depends_on: ["L11971"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11975_residual_stopped_green_supplier

[[theory/spine_potential/_index|..]]

***

**Standing.** Open, with no verification tier.

No proof or refutation is held. Finite packets do not supply the quantified family.

**Dependencies.** These are author premises at their recorded scopes.

- [[theory/spine_potential/L11971_stopped_green_boundary_consumer/_index|L11971]]: Clocks chosen separately for each comparator preserve a complete earlier-time induction and have an exact finite dual.

**Significance.** [[research/spine_potential/late_source_green/stopped_green/_index|The complete source-paid Green sketch]]
locates this claim, its controls, and the remaining all-band input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/stopped_green/evidence/_index|the exact evidence scope]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/stopped_green/evidence/main.py
```

## Roadmap

The [[research/spine_potential/late_source_green/stopped_green/residual_supplier|residual-source supplier]] remains open.
No quantitative converse from L529, original valuation-weight estimate,
or weaker-keystone classification is asserted.
