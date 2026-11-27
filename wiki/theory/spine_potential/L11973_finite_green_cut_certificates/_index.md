---
name: theory/spine_potential/L11973_finite_green_cut_certificates
desc: "A complete finite Green base and six exact boundary packets retain every original window and comparator future price."
tags: []
sources: []
id: L11973
statement: |
  Use the actual positive source laws and Green quantities of L11971.
  At q=1/4, G(K)<70 for every K<=8, including all eventual cycle tails.
  With every reference band priced at Gamma_J=400, retained rational
  ordinary-clock packets satisfy all boundary, window, and price
  inequalities of L11971 at (K,H)=(9,85),(12,90).
  Stopped-reference packets satisfy them at (9,75),(12,75).
  For R={odd x:3^N v=3 mod4, N=v2(x+1),v=(x+1)/2^N},
  the unrenormalized measures beta_K^R=2^(-K)1_(B_K intersect R)
  have analogous stopped packets at (9,85),(12,75), with original
  budget 128 and full reference budgets 400.
  Each packet precedes all-source descent. The packets are finite
  members of a simultaneous induction family, not an all-band supplier.
status: proved
tier: 0
depends_on: ["L11971"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11973_finite_green_cut_certificates

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11973_finite_green_cut_certificates/_proof|_proof]]: Complete author argument for L11973 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11973_finite_green_cut_certificates/_proof|the retained proof]].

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
