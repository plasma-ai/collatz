---
name: theory/spine_potential/L11988_uniform_priced_coarsening_supplier
desc: "A finite fully priced signed-support certificate for every residual interval is the open uniform input."
tags: []
sources: []
id: L11988
statement: |
  For every real N>=512 there exist a finite h>=1 and nonnegative rational
  allowances eta_M for every active residual image class such that all
  preceding clocks S_m(N)<=27/20 for 1<=m<h, sum_M eta_M<=27/20,
  and all inequalities (RC) of class_coarsening/suppliers hold with
  beta=(70,95,95,129), full finite-base prices and full class-band prices.
status: open
depends_on: ["L11979", "L11985", "L11986"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11988_uniform_priced_coarsening_supplier

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no verification tier.

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.
- [[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_index|L11985]] supplies the common-terminal identity and exact signed support rule.
- [[theory/spine_potential/L11986_scaled_green_base_and_charges/_index|L11986]] pays the continuum finite base and uniform source charges.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The quantified supplier remains open. Finite tests provide no universal propagation rule. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
