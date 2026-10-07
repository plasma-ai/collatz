---
name: research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/count_more_of_the_tree
desc: |
  Dormant door: the slack inventory of the 9/40 window accounting
  -- worst-case exponent charging, uncounted sterile rays and even
  nodes, single-level counting. Its class-tracked branch (states
  mod 3^k, min-over-lifts, exact-rational Perron certificates)
  graduated to the ladder claims L52/L148/L149; the residual slack
  (union over levels, ray mass) remains unexploited.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:05:00Z
updated: 2026-10-07T20:05:35Z
---

# research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/count_more_of_the_tree

[[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/_index|..]]

***

**Status: dormant** (its main branch graduated to claims; the residue
is real but nobody is pushing it).

**The approach.** The 9/40 proof deliberately undercounts the backward
tree in three ways, and each is an explicit refinement direction:

1. **Worst-case exponent charging.** The designated pair's exponents
   vary with the parent's residue mod 9, but Lemma E charges every
   child the worst case e <= 6, i.e. a size dilation of 64/3 per
   step. Tracking the residue class of each node and pricing each
   class by its actual exponent menu is the class-system idea:
   states = fertile residues mod 3^k, transitions = designated
   children with their true exponents, growth rate = the Perron root
   of the weighted transition system, certified in exact rationals.
2. **Uncounted mass.** Sterile children's rays and ALL even nodes
   (the rays above every counted odd node) are never counted; the
   floor counts odd tree nodes at one scale only.
3. **Single-level counting.** Only the deepest fitting level d is
   counted, not the union over levels -- a geometric factor is left
   on the table.

**What graduated.** Direction 1 is exactly the ladder filed in this
area:
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]] (k = 2,
theta = 27/64, the class-system realization of this door's direction
1) and its higher rungs
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] (k = 3,
theta = 149/256) and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] (k = 4,
theta = 41/64) -- each a claim with its own exact-rational Perron
certificate.

**What remains.** Directions 2 and 3 are cheap multiplicative-constant
gains at fixed theta (they cannot move the exponent past the class
system's Perron root); folding ray mass INTO the growth states -- a
genuinely two-dimensional (odd-depth, ray-height) count -- is the only
direction here that could move theta itself, and nothing on this
page's record prices it. Dormant, not walled: no obstruction is known,
the k-ladder simply dominated the effort while it paid.
