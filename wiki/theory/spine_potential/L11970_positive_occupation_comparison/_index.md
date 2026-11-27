---
name: theory/spine_potential/L11970_positive_occupation_comparison
desc: "The positive occupation strengthening fails at K=9 for every block length, although the scalar comparison there holds."
tags: []
sources: []
id: L11970
statement: |
  At q=1/4 use the actual horizon laws mu_K,nu_K of L11969,
  kappa=kappa(1/4), and Omega_B=sum_(0<=c<B)P_q^c.
  For every K>8 there exists an integer B>=1 such that
  Omega_B(mu_K)<=(9/10)kappa^(-K)Omega_B(nu_K) pointwise.
status: refuted
tier: 0
depends_on: ["L11969"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11970_positive_occupation_comparison

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11970_positive_occupation_comparison/_refutation|_refutation]]: Complete author argument for L11970 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11970_positive_occupation_comparison/_refutation|the retained refutation]].

**Dependencies.** These are author premises at their recorded scopes.

- [[theory/spine_potential/L11969_partial_sum_green_consumer/_index|L11969]]: An actual partial-sum comparison pays a Green renewal and yields nondivergence; the comparison is still an input.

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
