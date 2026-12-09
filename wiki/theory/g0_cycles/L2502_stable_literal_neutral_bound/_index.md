---
name: theory/g0_cycles/L2502_stable_literal_neutral_bound
desc: >-
  L2502: even stable literal forcing can have neutral norm core above the closure modulus.
tags: []
sources: []
id: L2502
statement: >-
  Every primitive minimum-three closed unit word recovered from
  stable power-of-two forcing for balanced epsilon in {1,2} satisfies
  core Res(X^K-2^E,P_e)<D.
status: refuted
tier: 0
depends_on: [L2494]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2502_stable_literal_neutral_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2502_stable_literal_neutral_bound/_refutation|_refutation]]: Argument and scope for L2502.

***

Here K=len(e), E=sum(e), D=2^E-3^K,
P_e(X)=sum_(i<K) 2^S_i*X^(K-1-i), and S_i is the prefix sum.
Core removes factors two and three from the absolute resultant.
Forcing f_i=2^r_i recovers e_i=epsilon_i+r_(i+1)-r_i.

The [refutation](_refutation.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] defines stability.
Bounded forcing coefficients alone do not bound the relevant norm.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated refutation of neutral-norm bounds from stable literal forcing alone is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a forcing-sensitive strict norm bound in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
