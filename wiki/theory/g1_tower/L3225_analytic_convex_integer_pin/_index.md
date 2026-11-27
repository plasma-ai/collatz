---
name: theory/g1_tower/L3225_analytic_convex_integer_pin
desc: "Positive analytic moments with convex two-place valuations can retain an integer pin."
tags: []
sources: []
id: L3225
statement: |
  There exist positive integers u_j coprime to six, u_0=1,
  such that F(X)=sum_(j>=0)(2/3)^(j^2) u_j X^j
  has real radius of convergence at least 8/3,
  F(4/3)=2^14 in R and F(4/3)=-39 in Q_2.
  Thus strict convexity of the two/three-adic coefficient valuations,
  positive real analytic convergence and a fixed two-adic source
  do not imply unbounded nonzero primitive original-form surplus.
  At the corresponding empty-prefix depth-one source M=25,
  every integer form AM+B with nonzero value satisfies
  v2(25A+B)-log2(|A|+|B|)<=log2(25).
  These moments are not asserted to be coefficients of an H1 orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:16:40Z
---

# theory/g1_tower/L3225_analytic_convex_integer_pin

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3225_analytic_convex_integer_pin/_proof|_proof]]: Positive analytic moments with convex two-place valuations can retain an integer pin. Proof.

***

**Standing.** Author-recorded, tier 0. The proof has not received
independent whole-statement review. No conclusion of L527 is asserted.

The [proof](_proof.md) supplies the argument. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/_index|evaluated-kernel sketch explains its role and the remaining source-height problem]].

**How to verify.** Read the proof and its exact hypotheses. Run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence/_index|portable exact checks for the image identities, finite forms and controls]].
The finite calculations test the argument; the all-order conclusions rely
on the written proof.

## Roadmap

This claim supplies the stated algebraic or countermodel input. The
source-dependent cofinal primitive-height estimate and selection on one
arbitrary H1 orbit remain open; neither is a consequence of finite tests.
