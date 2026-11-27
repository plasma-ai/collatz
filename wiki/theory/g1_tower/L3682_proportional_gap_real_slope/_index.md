---
name: theory/g1_tower/L3682_proportional_gap_real_slope
desc: An exact real-tail majorant and separation from positive integers certify individual
  source slopes; cofinal existence remains open.
tags: []
sources: []
id: L3682
statement: For the canonical source, let rho_infinity be the coefficientwise real
  reset sum and write Q_U=c1 x-c0 for U in S_h with sixty-coordinate one-norm ||u||_1.
  At a=3, |c0-c1 rho_infinity|<=D nu_h ||u||_1, where nu_h=(4/3^10)(1+(3/2)^10)(9/4)^(2h)(821/1000)^(5h(h+1)/2)(234/1000)^(3h+3)/(1-234/1000).
  For every odd a>=3 the real bank has sign -eta and 15/a^10<=|rho_infinity|<(5/2)15/a^10<1/2.
  Thus for eta=1, |c1|>D nu_h ||u||_1 excludes every positive integer root; for eta=-1,
  |c1|>2D nu_h ||u||_1 suffices. The unrounded bound has log2(nu_h)<=-(5/2)(log2(3)-13/10)h^2+O(h).
  No real value is identified with the dyadic bank. If A_U=0 and C_U!=0 in the field,
  the product formula also gives log2||u||_1>=(5/2)log2(a)h^2-O_a(h).
status: proved
tier: 0
lean: Collatz.L3682.claim
depends_on:
- L3650
- L3663
- L3667
created: '2026-10-27T21:40:00Z'
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3682_proportional_gap_real_slope

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3682_proportional_gap_real_slope/_proof|_proof]]: An exact real-tail majorant and separation from positive integers certify individual source slopes; cofinal existence remains open. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. The declaration named in the `lean:`
field, `Collatz.L3682.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays author-recorded (tier 0).
The fixed proportional-gap tape exclusion remains open.

**Dependency roles.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the reset sum and the same original bank]]; [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 supplies the twenty-coordinate source and projection]]; [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the degree-two source, integral denominator and five descent equations]]. The Lean proof uses the Lean modules of L3650, L3663 and L3667.

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_slope|The remaining issue is a cofinal existence theorem for admissible source inputs with the stated slope and value-height margin]]. The product-formula estimate covers only the specified field syzygies.
