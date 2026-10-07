---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction
desc: |
  Open door: the g -> g+1 filtration induction for every g. L163 is
  the g = 1 -> 2 case; the (a)-identity supplies the generation-g+1
  cut family from the generation-g family; what is missing is the
  witness step at general g -- for every g, a pair equal on Phi_g
  and different at generation g+1.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T22:32:18Z
---

# research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/_index|..]]

***

**Target.** Prove, for every g >= 1: the finite truncation Phi_g of
the affine filtration is not (g+1)-generation determining. L163 is
the g = 1 case. A proof for all g upgrades the filtration-growth
conjecture of the boundary-consumption system (L133) to a theorem:
NO fixed truncation is transition-stable -- the carrier of the exact
backward recursion must grow without bound.

**What is in hand.** The claim's part (a) generates the
generation-(g+1) cut family from the generation-g family by one
explicit substitution (one 3-power, one new additive term), so the
CUTS at every g are derived, not conjectured. The witness machinery
of part (b) -- adjacent-x pairs at a scale K, one exact-equality
pivot cut, margin control on all other bits -- is the g = 1 -> 2
instance of the needed step.

**What is missing.** For general g the pivot must be a genuinely
generation-(g+1) cut (not expressible over Phi_g), and the margin
analysis must control the full generation-g bit family, whose size
grows with g. Two candidate routes: generalize the adjacent-x
construction (find per-g exact-equality anatomies like the K-even
family), or run the separation machinery of
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]
against the generation-g threshold family (its off-lattice Lemma A
covers every one-generation threshold shape at every branch exponent
m; extending it to generation-g cuts, and separating cuts WITHIN the
affine family across generations, is new). A refutation would be at
least as valuable: a truncation found transition-stable refutes the growth
conjecture itself -- a major result, not a failure of the approach.

**Consumers.** The
[[research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case/_index|affine_refinement_case]]
door on L152 sketches a reduction of the affine half of the coarsening question
to a separation statement between filtration generations, which it identifies
with this induction. Only the sketch is recorded there, and the link is looser
than an identity: that door's pivot cut must still carry one-generation data,
while this induction asks only that Phi_g fail to be (g+1)-generation
determining.
