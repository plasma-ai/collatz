---
name: theory/g1_tower/L3667_proportional_gap_weighted_descent
desc: Five descent equations and a weighted input norm give a positive quadratic height
  budget, with integer escape still open.
tags: []
sources: []
id: L3667
statement: For odd a>=3 and eta=+/-1, use F=Q(t), t^20=2, the projection pi and two-source
  auxiliary of L3663, with ell=2 and m=4h+4, h>=1. The conditions pi(A_U t^e)=pi(t^e)pi(A_U),
  e=3,8,11,15,16, define a saturated rank-55 integer lattice S_h in Z^60 and give
  Q_U(x)=D(pi(A_U)x-pi(C_U)) in Z[x], where D=2^d a^(28h+60), d=ceil((234h^2+804h+78)/20).
  Every Q_U has dyadic value at least K=d+ceil((65h^2+890h+622)/20), allowing zero.
  The rational real-tail majorant in the proof controls its complete coefficient norm.
  At a=3, with p_h=13h^2+80h and E_h(U)=(2^p_h U,c_1(U)), Minkowski supplies a nonzero
  input whose output norm is at most 2^((3862/275)h^2+O(h)). If that output is nonzero,
  its raw value-height surplus is at least (997/1100)h^2-O(h). Nonzero output or integer
  escape is not asserted.
status: proved
tier: 0
lean: Collatz.L3667.claim
depends_on:
- L3663
- L3650
created: '2026-10-27T16:00:00Z'
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L3667_proportional_gap_weighted_descent

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3667_proportional_gap_weighted_descent/_proof|_proof]]: Five descent equations and a weighted input norm give a positive quadratic height budget, with integer escape still open. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
precisely the recorded statement; no independent review is claimed. The
declaration named in the `lean:` field, `Collatz.L3667.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the card
stays author-recorded (tier 0). The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 supplies the field identity and common denominator]]; its stronger rationality condition is replaced here by the five stated equations, and the dyadic tail bound for these forms is proved here. The Lean proof uses the Lean modules of L3663.

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact construction evidence reconstructs the finite checks and symbolic certificates]].
Finite lattice successes do not establish a cofinal height or basis theorem.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape|The weighted escape sketch isolates the missing ordinary basis bound and its exact finite tests]].

- [ ] The proof takes two facts from L3663's proof that L3663's statement does
  not assert. The first is the multiplier-leading term, display (4) there,
  used for the rank of the five equations. The second is the coefficientwise
  multiplier divisibility of its section "Complete common denominator", used
  to make those equations integral. A proof of both facts on this page, or a
  clause for them in L3663's statement, would close this.
