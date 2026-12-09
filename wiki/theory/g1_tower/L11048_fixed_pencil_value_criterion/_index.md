---
name: theory/g1_tower/L11048_fixed_pencil_value_criterion
desc: "A fixed positive polynomial pencil supplies unbounded primitive gain if its two source values are rationally independent, equivalently if its shortest source-congruence vectors diverge."
tags: []
sources: []
id: L11048
statement: |
  Let P,R in Z[X] be linearly independent, have the same degree N>=1
  with positive leading coefficients, and be positive for every real X>=0.
  Let xi in Z_2 with u=P(xi),v=R(xi) both nonzero and
  e=min(v2(u),v2(v)). For each integer K>e let Lambda_K={(a,b) in Z^2:
  v2(au+bv)>=K}, with v2(0)=infinity, and let mu_K be its least
  nonzero Euclidean vector length. Then mu_K tends to infinity iff
  u,v are Q-linearly independent. If they are independent, for every
  integer K>e there are integers a,b>0 for which the primitive polynomial
  J=primitive(aP+bR) has degree N, is positive on X>=0, and
  (v2(J(xi))-log2||J||_1)/N >=
  (e+log2(mu_K)-log2 C)/N, where
  C=(8/sqrt(3))*sqrt(||P||_1^2+||R||_1^2).
  Thus these primitive gains are unbounded. This theorem does not
  establish value independence for the Thue-Morse source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11048_fixed_pencil_value_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11048_fixed_pencil_value_criterion/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11048_fixed_pencil_value_criterion/_proof|proof]] has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated fixed-pencil rational-independence criterion is closed at author standing (tier 0; no independent review or Lean formalization). Establishing rational independence (or diverging shortest source-congruence vectors) and closing the obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] remains open.
