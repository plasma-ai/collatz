---
name: theory/g1_tower/L3358_odd_place_source_radii
desc: "Every fixed odd prime has radius one for the full source and integer current series, so adjoining finitely many odd disc radii gives no product gain."
tags: []
sources: []
id: L3358
statement: |
  Let a>=3 be odd, eta=+1 or -1, and suppose one positive integer
  shortcut orbit has infinitely many odd and even steps. Let e_m be
  its even gap after m odd steps and J_m=sum_(i<=m)e_i. Retain
  f_m=eta 2^J_(m-1)(2^e_m-1), W_m=2^J_m((a-2)z_m+eta),
  where z_m is the odd state after m odd steps and the following
  even gap, and J_-1=0.
  Write L_-=liminf J_m/m and L_+=limsup J_m/m. Then
  R_infinity(f)=2^(-L_+) and R_2(W)=2^(L_-).
  For every fixed odd prime p, R_p(f)=R_p(W)=1. Thus for every
  finite set S of odd primes, R_infinity(f) R_2(W)
  product_(p in S) R_p(W)=2^(L_--L_+)<=1.
  The assertion concerns these disc radii only, not every analytic
  continuation domain or every possible arithmetic rationality criterion.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3358_odd_place_source_radii

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3358_odd_place_source_radii/_proof|_proof]]: Positive integer growth, odd-run endpoints and exact atom valuations determine the stated radii.

[[theory/g1_tower/L3358_odd_place_source_radii/evidence/_index|evidence/]]: Exact odd-prime atom valuations at five actual integer controls.

***

Author-recorded, tier 0. No independent verification or whole-pillar proof is asserted.

The [proof](_proof.md) derives the odd-prime valuations directly by binomial expansion and uses positivity and integrality for the linear bound on J_m.
The [evidence](evidence/_index.md) checks the valuation identity on actual controls; the infinite radius equalities use the written proof.

## Roadmap

[[theory/g1_tower/L3355_geometric_source_windows/_index|The current-series formulation supplies the associated contact-window context]].
This proof does not use any external rationality theorem and does not identify the two earlier polynomial families with the full source.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|The current-row sketch identifies the cofinal arithmetic estimate still needed for L527]].
