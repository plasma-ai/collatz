---
name: theory/spine_potential/L11972_early_stopped_band_capacity
desc: "The moving all-odd atom has sharp earlier-clock capacity 1/(2b), even when all earlier visits are summed."
tags: []
sources: []
id: L11972
statement: |
  Use T,P_q,beta_J and R(J,tau) as in L11971.
  Let q=1/4, b=(3/2)^(1/4), K>=0, and 1<=H<=K+1.
  Set Y=3^H 2^(K+1-H)-1 and A=2^(-K)b^H.
  For every J>=0,
  sum_(0<=c<H)(P_q^c beta_J)(Y)<=A/(2b).
  Consequently every stopped reference R(J,tau), tau(x)<H,
  has R(J,tau)(Y)<=A/(2b). Equality is attained at J=K+1
  by the useful predecessor 3*2^K-1 at clock H-1.
  With Gamma_J=400 theta^J, theta>=1 and nonnegative paid
  reference prices, no positive stopped-reference certificate of
  L11971 for beta_K can have H<=K+1.
status: proved
tier: 0
depends_on: ["L11971"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11972_early_stopped_band_capacity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11972_early_stopped_band_capacity/_proof|_proof]]: Complete author argument for L11972 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11972_early_stopped_band_capacity/_proof|the retained proof]].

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
