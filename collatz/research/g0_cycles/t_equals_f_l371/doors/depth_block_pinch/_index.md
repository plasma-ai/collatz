---
name: research/g0_cycles/t_equals_f_l371/doors/depth_block_pinch
desc: |
  Dormant door: use the 2-adic transfer's converse -- a cycle
  minimum with zero-run depth r forces block count
  m <= (K - r + 2)/2 -- as a joint constraint in bottom-of-window
  attacks: depth-surviving candidates carry a block-count
  certificate that can be jointly infeasible with the rung.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:54:42Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/t_equals_f_l371/doors/depth_block_pinch

[[research/g0_cycles/t_equals_f_l371/doors/_index|..]]

***

**The approach.**
[[theory/g0_cycles/L371_t_equals_f/_index|L371 Theorem C's 2-adic
transfer]]
([_proof.md](../../../../../theory/g0_cycles/L371_t_equals_f/_proof.md) section 5) reads both ways:
v2(x_min + 1) = s_1 <= K - 2m + 2 caps depth by block count, and conversely
a minimum with zero-run depth r certifies m <= (K - r + 2)/2. Any
bottom-of-window attack that pinches candidates by 2-adic depth can
therefore attach a free block-count certificate to every survivor: at a
rung with m fixed, all candidates with r > K - 2m + 2 are dead by word
geometry alone -- the pinch and the rung are jointly infeasible in the
deepest 2-adic stratum of the floor's neighborhood.

**Why dormant.** Nothing is wrong with the move; it awaits a
bottom-of-window instrument to compose with. The constraint is structural
rather than quantitative at the corner (integer minima have bounded depth
while the cap sits near K), so its bite is at small-K cells or inside
enumeration-shaped attacks that stratify by depth.
