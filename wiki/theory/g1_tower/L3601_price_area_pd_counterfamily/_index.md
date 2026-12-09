---
name: theory/g1_tower/L3601_price_area_pd_counterfamily
desc: Exact low-price pole profiles give positive drift of a weighted price-area resource on actual present-dominated intervals.
tags: []
sources: []
id: L3601
statement: |
  Assume the fixed-dimensional Evertse estimate used by L3580.
  Take s=12, w_r=2^(1-r), kappa=1/100, lambda=161/100, and the finite
  envelopes Psi_p of L3600. Put V(B)=2*Psi_kappa(B)-Psi_lambda(B).
  There are infinitely many positive integers with two consecutive
  present-dominated maximal odd-run anchors of depths 128 and 128,
  separated by one even step, whose exit banks B0,B1 satisfy
  V(B1)-V(B0)=3687/25. The next pd anchor also has depth 128 and
  follows B1 after one even step, so both exit clearances equal 382.
  The same interval is present-dominated for discount c=1/10.
  In particular the uniform interval estimate
  V(B1)-V(B0)<=-eta*(e1-e0)+(s+2) is false for every eta>=0.
  No arbitrary O_s(1) bound or H1-restricted accumulated bound is refuted.
status: proved
tier: 0
depends_on: [L3580, L3600]
created: 2026-10-26T20:41:31Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3601_price_area_pd_counterfamily

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3601_price_area_pd_counterfamily/_proof|_proof]]: Uniform pole-profile reduction, an actual pd realization, and the positive area drift.

[[theory/g1_tower/L3601_price_area_pd_counterfamily/evidence/_index|evidence/]]: Exact finite arithmetic for the full-profile pd counterfamily and the finite matched-profile control.

***

**Standing.** Author-recorded, tier 0. The argument determines the complete
low-price envelopes asymptotically on an explicit integer family; an exponent
scan alone does not establish them. The [proof](_proof.md) also establishes
actual present domination, including the unknown distant integer tail.

**Dependency role.**
[[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580 supplies the
fixed-dimensional estimate for nonresonant runs]].
[[theory/g1_tower/L3600_vanishing_rank_energy/_index|L3600 supplies finiteness
of the weighted envelopes]]. Both source uses retain positive integrality.

**How to verify.** Read the proof and run the
[[theory/g1_tower/L3601_price_area_pd_counterfamily/evidence/_index|exact
rational-orbit and finite fringe checks]]. The large-parameter threshold
is ineffective; its existence is proved, not numerically certified.

The counterfamily blocks a proposed local completion of the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|whole-target
energy argument]]. Its varying positive seeds are not one H1 orbit. A
bound on accumulated losses along one fixed H1 orbit remains open.

## Roadmap

The stated price-area positive-drift counterfamily is closed at author standing (tier 0; no independent review or Lean formalization). Bounding accumulated losses along one fixed H1 orbit in [[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|the gap-energy argument]] remains open.
