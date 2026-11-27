---
name: theory/spine_potential/L11978_partial_sum_green_supplier
desc: "The complete Green partial-sum comparison is a sufficient alternative to the residual stopped supplier; its uniform bound is open."
tags: []
sources: []
id: L11978
statement: |
  With the fixed positive horizon laws of L11969, q=1/4,
  delta=9/10, and theta=2^(r_*-1/4), where
  r_*=log_3(log(2)/log(3/2)), every K>8 and every n>=1 satisfy
  <mu_K,H_n><=A_K<nu_K,H_n>,
  A_K=(9/10)theta^(-1)kappa(r_*)^(-K).
  Both sides retain the full actual futures of the same unchanged
  positive original integers at every horizon.
status: open
depends_on: ["L11969"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11978_partial_sum_green_supplier

[[theory/spine_potential/_index|..]]

***

**Standing.** Open, with no verification tier.

No proof or refutation is held. Finite packets do not supply the quantified family.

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
