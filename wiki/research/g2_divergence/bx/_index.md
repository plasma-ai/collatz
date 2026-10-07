---
name: research/g2_divergence/bx
desc: |
  The bx family, the backward-explosion (BX) line: backward-tree growth
  in class-A members with the BX package (for genuine T, the backward
  tree of 1) -- the BX package, the backward-tree floor, the BX2
  ancestry dichotomy, the level-3 phase engine, and the W-SAT
  (Ax2-window-saturating) engine witness. Open: the threshold package,
  sharper floor exponents, whether a BX(eps, infinity) member can have a
  divergent point, and full-class non-entailment beyond W-SAT.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T21:32:31Z
---

# research/g2_divergence/bx

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/bx/backward_package_bx_l96/_index|backward_package_bx_l96/]]: Two remainders of L96's backward package: the dormant threshold form
BX_R0(eps, K), imposing BX3's existence-iff only above a size
threshold R0 -- what j = 1 members with b >= 5 (R0 = (b+3)/2) and
j >= 2 members with all offsets congruent mod 3^K actually satisfy --
and the open other half of the offset-class mixing question, whether
any exotic labeling rescues mixed j >= 2 members at level 1. A
refutation there would turn the 'can fail' clause into a clean
unmixed-iff-threshold dichotomy.

[[research/g2_divergence/bx/backward_tree_floor_l97/_index|backward_tree_floor_l97/]]: Sharpening the exponent of L97's x^(1/4) ancestry floor: replace
worst-case steering by a phase average over the mod-9 doubling
6-cycle, from the same axiom subset, certified by an integer transfer
matrix and an exact rational Perron-type certificate, and refine
mod 27, 81, ... with deeper package levels. The first rungs are
realized (L95 at level 2; L103 and the windowed L130, above 7/16, at
level 3); open are the deep-level limit of the certified class-wide
exponent and a package-level axiomatization of the windowed format's
additive advantage.

[[research/g2_divergence/bx/bx2_ancestry_structure_l98/_index|bx2_ancestry_structure_l98/]]: What L98 frames but does not settle: does any class-A member with the
backward package BX(eps, infinity) have a divergent point? Repairing
an S*-style witness means attaching a backward forest to its divergent
ray, floored at x^(1/4) by the unit branch, capped near x^(1/2) by
Ax1's mass bound, with every label forced by one 3-adic root label
(BX2). A worst-phase Perron lower bound above 1/2 at any level,
uniform in that label, closes the question negatively; no construction
is recorded.

[[research/g2_divergence/bx/level3_phase_engine_l103/_index|level3_phase_engine_l103/]]: The one recorded sharpness attack on L103's level-3 engine, and why it
fails: a class-A member whose odd backward steps saturate Lemma S's
2-Lipschitz bound s~(O(x)) = 2 s~(x) would make the one-step format's
booking sharp, but the saturation is Ax2-infeasible at the class
interface s >= 1, C1 >= 1 (algebraic gap (4/3)(s + C1) > 0), and the
relaxed corner s = C1 = 0 would pin an infinite backward orbit at
size 0. The surviving witness shape, saturating Ax2's own window, is
carried at L156.

[[research/g2_divergence/bx/wsat_engine_witness_l156/_index|wsat_engine_witness_l156/]]: Open beyond L156's fenced W-SAT witness: a counting-compatible surgery
-- a witness violating SL(i)'s upper face while satisfying Ax1's
two-sided counting, which W-SAT cannot -- so full-class non-entailment
stays open; a threshold-rung engine consuming the odd-step bound only
above size T C1, unbuilt; and an exponent-mode witness at rate
2^(-31/32), where properness obstructs unbounded fast steps (that it
forces an amortized window is unproved). Walled: the unfenced form,
broken by five eps = -1 periodic roots and by u0 = 2 at eps = +1.

***

The bx family studies backward-tree growth in class-A members with the BX
package: the package itself (L96), the x^(1/4) backward-tree floor (L97), the
BX2 ancestry dichotomy (L98), the level-3 phase engine (L103) and the W-SAT
witness (L156). The counting-grade no-go (L71) shows the Ax1-Ax3 counting inputs
cannot make the model bad set null; BX is strictly beyond them, yet the
two-track members S_W satisfy the full package (L99), so no proven rung excludes
a positive-density bad set. What BX does exclude is the log-thin ghost shape
(L98).
