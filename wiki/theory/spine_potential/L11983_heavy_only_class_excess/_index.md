---
name: theory/spine_potential/L11983_heavy_only_class_excess
desc: "A signed coarsening excess cannot be paid only by atoms exceeding five pool means."
tags: []
sources: []
id: L11983
statement: |
  For the actual pools at N>=512,m>=1, let D_M=sum_(O_M)H_m,
  L_M=5D_M/#O_M and S0(N)=sum_(M>=1)q_M=b/(2-b)+b/((3-b)N).
  The proposed bound
   S_m(N)-S0(N)<=sum_(active M)q_M(3^M-1)/D_M
                           *sum_(A_M)(H_m-L_M)_+
  holds for all N,m.
status: refuted
tier: 0
depends_on: ["L11979"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11983_heavy_only_class_excess

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11983_heavy_only_class_excess/_refutation|_refutation]]: Author argument for L11983 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11983_heavy_only_class_excess/_refutation|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
