---
name: theory/spine_potential/L11981_weighted_class_coarsening_supplier
desc: "A uniform weighted coarsening bound for the actual residual image classes is open."
tags: []
sources: []
id: L11981
statement: |
  With J_N,A_M,O_M,q_M and xi_M^m defined in class_coarsening/definitions,
  for every real N>=512 and every integer m>=1,
  S_m(N)=sum_(M>=1)q_M(N)xi_M^m(N)<=27/20.
  All active source classes, actual endpoints and complete H_m futures are retained.
status: open
depends_on: ["L11979"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11981_weighted_class_coarsening_supplier

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no verification tier.

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The quantified supplier remains open. Finite tests provide no universal propagation rule. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
