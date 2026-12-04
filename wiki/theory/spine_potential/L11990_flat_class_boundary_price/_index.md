---
name: theory/spine_potential/L11990_flat_class_boundary_price
desc: "The specified flat class-band singleton rule fails at the retained source 63728127."
tags: []
sources: []
id: L11990
statement: |
  Let V(1)=g1,V(2)=g2,V(z)=256 for 3<=z<=1024, and
  V(z)=beta_X(2^J+1) for z>1024 in B_J intersect X, beta=(70,95,95,129).
  For every residual original E in B_K, the flat cut H=11K pays
  2^-K[H_H(E)+f_H(E)V(T^H(E))]<=129.
status: refuted
tier: 0
depends_on: ["L11986"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11990_flat_class_boundary_price

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11990_flat_class_boundary_price/_refutation|_refutation]]: Author argument for L11990 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11990_flat_class_boundary_price/_refutation|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11986_scaled_green_base_and_charges/_index|L11986]] pays the continuum finite base and uniform source charges.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
