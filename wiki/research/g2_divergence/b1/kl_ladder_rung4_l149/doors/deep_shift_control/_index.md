---
name: research/g2_divergence/b1/kl_ladder_rung4_l149/doors/deep_shift_control
desc: |
  Open door: design an empirical control of Lemma F's recursion
  that exercises deep-shift activations (s > 21 of smax = 54). The
  direct route -- exact box-closure counts at heights y > 54 --
  is infeasible (counts grow at least like box^theta ~ 2^{0.64 * 54}). The
  proof does not need it (Lemma F is shift-uniform and fully
  proved); the control's coverage asymmetry is the k = 4 rung's one
  stated verification limitation, and closing it cheaply is a real,
  open design problem.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-10-31T20:50:13Z
---

# research/g2_divergence/b1/kl_ladder_rung4_l149/doors/deep_shift_control

[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/_index|..]]

***

**The gap being controlled.** Lemma F's inequality is empirically checked on the
k = 4 tables by exact backward box-closure search at real (quarter-integer)
heights: hundreds of (w, y) pairs, zero violations. But an (s, r27) term only
ACTIVATES (contributes a child count > trivial) once y crosses its threshold,
and the feasible y-range crosses thresholds only for s <= 21. The rows
s = 22..54 of every class table are verified structurally (each row's child
residues checked against real ray elements for fertile odd w <= 1000, with
lift-image exactness) but the recursion
inequality itself has never been watched to fire through them: at k = 4 the full
eighteen-term sum needs y > 54, i.e. boxes of size 2^54 w, where the closure
count itself is at least ~box^0.64 (theta_4 is a floor, not the growth rate) --
beyond exact enumeration; the full-mode control's deep spot checks stop at boxes
2^21 w. (At k = 3 the analogous gap did not exist: y = 20 > smax = 18 was
feasible and exercised the full sum. The gap is new at k = 4 and will worsen up
the ladder -- see
[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence/_index|rung_five_and_the_fence]].)

**Why the theorem does not wait on this.** Lemma F's proof
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof|L52's proof]]
Section 1) is shift-uniform: the injection and disjointness
arguments never case on s, so there is no s-dependent branch that
deep activation could expose. The control gap is about empirical
REDUNDANCY -- a second, independent witness for the deep rows --
not about a hole in the argument.

**Design directions (untried).**

- *Partial deep sums.* At y in (30, 40], the terms s <= 30
  activate; boxes 2^{30..40} w (~10^9-10^12 times w) are still far
  past the 2^21 w the control reaches -- too large to enumerate,
  but a LOWER bound on G_w(y) restricted to a pruned subtree (e.g.
  counting only the certificate's own recursion tree, depth-capped)
  could be compared against the partial sum of the recursion's RHS:
  a pass is a genuine witness for the deep terms, while a shortfall
  is inconclusive (the pruned count understates G_w(y)), not a
  conviction. One-sided, so soundness-preserving.
- *Modular sampling.* The recursion is a sum over child classes;
  sampling children by residue class and counting closures inside
  one class at a time divides the box by ~54 but breaks the exact
  inequality into per-class estimates -- needs care to keep the
  comparison one-sided.
- *Synthetic small-alpha models.* Replace C by a toy map with the
  same ray/window combinatorics but slower growth (so deep boxes
  stay enumerable), and exercise the LITERAL Lemma F statement at
  s up to smax there. This tests the recursion FORMAT at depth,
  not C itself -- weaker, but genuinely deep.

**What would close the door.** Any exact, one-sided control whose
activation set provably includes shifts s > 21 on the real map --
or a proof-level argument that the s-uniformity of Lemma F makes
deep-shift empirical redundancy vacuous (in which case the door
walls with that argument recorded).
