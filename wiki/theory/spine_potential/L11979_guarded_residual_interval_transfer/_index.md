---
name: theory/spine_potential/L11979_guarded_residual_interval_transfer
desc: "Guarded residual blocks and shifted intervals retain every source, endpoint and earlier clock."
tags: []
sources: []
id: L11979
statement: |
  With the classes and intervals defined in class_coarsening/definitions,
  for x=2^M v-1 in R and y=(3^M v-1)/2,
  H_n(x)=sum_(t<min(n,M+1))b^t+a b^M H_max(n-M-1,0)(y).
  The image residues modulo 2*3^M and the half-open image intervals are exact.
  For N>=512,n>=1,m=max(n-2,0), the four transfers (1) in the proof hold,
  with finite source charges e0,e2,dC,cR and all continuation clocks below n.
  No mean over changing original sources is used.
status: proved
tier: 0
depends_on: ["L11974"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11979_guarded_residual_interval_transfer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_proof|_proof]]: Author argument for L11979 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_proof|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11974_binary_source_green_reduction/_index|L11974]] supplies the guarded C deletion identity and its exact source masks.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
