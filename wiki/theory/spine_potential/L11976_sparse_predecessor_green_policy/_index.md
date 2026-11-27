---
name: theory/spine_potential/L11976_sparse_predecessor_green_policy
desc: "The specified depth-12 shortcut family costs more than 824 at the retained high atom; the full stopped cone is not refuted."
tags: []
sources: []
id: L11976
statement: |
  Use T,B_K,f_t,H_n,R(J,tau),C(J,tau) as in L11971.
  Let E=63728127, K=25, H=275, Y=T^H(E), q=1/4.
  Enumerate all guarded positive predecessors z of T^a(E) at
  depth 0<=r<=min(12,a-1), for 1<=a<=H. They reach Y at c=H-a+r<H.
  For each z retain a clock maximizing f_c(z), breaking ties by the
  first pair in increasing a then r. For each band J containing such
  z form one stopped law: use its retained clock on listed z and zero
  on every other x in B_J. Price it at 400-C(J,tau).
  There is a nonnegative mixture of these finitely many laws covering
  2^(-K)f_H(E)delta_Y whose total price, including
  2^(-K)H_H(E), is at most 400.
status: refuted
tier: 0
depends_on: ["L11971"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11976_sparse_predecessor_green_policy

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11976_sparse_predecessor_green_policy/_refutation|_refutation]]: Complete author argument for L11976 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11976_sparse_predecessor_green_policy/_refutation|the retained refutation]].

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
