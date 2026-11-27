---
name: theory/g1_tower/L3966_periodic_source_quotient
desc: "Circuit images give the complete paid quotient, and periodic endpoint compression preserves its two-local source image."
tags: []
sources: []
id: L3966
statement: |
  Let C and E be rational matrices with the same N columns, let E have
  two rows, and let the W_i be positive rationals. On E(ker C) define
  h(z)=min_{Cb=0,Eb=z} sum_i W_i |b_i|.
  Its unit ball is exactly the convex hull of zero and the images of all
  weighted-l1-normalized circuit vectors of C, where a circuit has
  minimal nonempty dependent column support. Rational images have
  rational optimal lifts. If W_i dominates the l1 norm of column E_i,
  h dominates original image height. Complete coefficient clearing,
  coefficient-gcd removal and full primitive image division recover
  this rational-lift price, with the same dyadic precision loss as the
  primitive image division.
  Suppose some augmented columns v_i=(C_i,E_i) and their weights lie
  on finite phase chains v_l=v_*+R^(-l)(v_0-v_*),
  W_l=W_*+R^(-l)(W_0-W_*), 0<=l<=m, where R is positive rational,
  R!=1, and v2(R)>0. Retaining each chain's two endpoints preserves
  h exactly and also preserves the complete augmented column module
  over Z_(2). In particular it preserves E(ker_(Z_(2)) C), the
  source-value ideal and every two-local source congruence. The
  replacement coefficients are nonnegative and integral at two.
  Repeated complete parity cells satisfy these hypotheses on columns
  whose entire contact footprint lies inside the periodic piece;
  boundary columns and all original-prefix costs must be retained.
  This supplies no cofinal paid-height bound for an arbitrary word.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:31:25Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L3966_periodic_source_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3966_periodic_source_quotient/_proof|_proof]]: Exact circuit quotients and endpoint replacement over both the reals and the localization at two.

[[theory/g1_tower/L3966_periodic_source_quotient/evidence/_index|evidence/]]: Exact complete hulls, periodic replacement matrices, source images, full primitive witnesses and signed controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary finite-dimensional statement. It neither proves L527 nor
asserts that a selected endpoint family is sufficient on an arbitrary H1
word. No independent verification or claim of priority is made.

The circuit construction prices every lift in the chosen contact kernel.
The compression theorem removes repeated interior columns without changing
either this price or the arithmetic source image. It applies to the full
original image, including its constant coordinate. Real convexity alone
would not establish the two-local conclusion.

## Controls and scope

The same identities hold on the seed-seven orbit and the signed cycle
through seventeen. Their exact zero forms survive compression. The
multiplier-five cycle at one has a rank-one image, which is also preserved.
Thus compression itself excludes no cycle; the missing assertion is useful
nonzero gain at the actual source. The affine control remains
$\Delta(s)=9(s-7)/4096$.

The [mixed-gap construction](../L3967_mixed_gap_certificates/_index.md)
uses a special grouped source with an explicit coefficient estimate.
The [joint height problem](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/mixed_gap_selection.md)
retains the bounded-defect first test and its open cofinal estimate.

## How to verify

Run `uv run --no-sync python wiki/theory/g1_tower/L3966_periodic_source_quotient/evidence/main.py`.
The [evidence entry point](evidence/_index.md) reconstructs exact circuit
hulls, replacement matrices, local images, primitive witnesses and controls.
It reuses the retained L3965 evidence's elimination and certified minimum
helpers; this is a computational dependency, not a premise of the proof.

## Roadmap

The stated finite quotient and compression theorem has no open proof step.
A cofinal bound on the arithmetic minima of a word's compressed quotient
remains open, including the price of every boundary and nonperiodic gap.
