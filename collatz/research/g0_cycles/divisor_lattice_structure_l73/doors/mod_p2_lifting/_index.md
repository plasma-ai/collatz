---
name: research/g0_cycles/divisor_lattice_structure_l73/doors/mod_p2_lifting
desc: |
  Door (dormant): refine the relation lattice mod p^2. L_{p^2} is a
  sublattice of L_p of index 1 or p (a Wieferich-type dichotomy per
  prime); which primes lift and what the refined lattice yields against
  window pairs is unexplored.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:32:49Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/divisor_lattice_structure_l73/doors/mod_p2_lifting

[[research/g0_cycles/divisor_lattice_structure_l73/doors/_index|..]]

***

**Status: dormant.**

**The approach.** Replace the modulus p by p^2 in the relation lattice:
L_{p^2} := {(u, v) in Z^2 : 2^u 3^v = 1 (mod p^2)} is the kernel of the
composite map L_p -> (Z/p^2)^* induced by (u, v) |-> 2^u 3^v, whose image
lies in the kernel of (Z/p^2)^* -> (Z/p)^*, a cyclic group of order p. So
L_p/L_{p^2} embeds in a group of order p, and [L_p : L_{p^2}] is 1 or p —
a Wieferich-type dichotomy per prime. In the index-1 case, divisibility
by p^2 costs nothing beyond divisibility by p (the whole lattice lifts);
in the index-p case, p^2-divisibility carves out a proper sublattice and
every p^2-divisible member is rarer by a factor p in lattice density.

**What it might yield.** The valuation statements of
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]] control v_p along a single
ray; a mod-p^2 lattice controls v_p >= 2 across the whole family at once.
A consumer wanting "most window members are p^2-free" (squarefree-type
inputs to size or counting arguments) would start here.

**Why dormant.** Nothing is wrong with the approach; it is recorded in
the proof's remarks and has simply not been pushed. No consumer needs
the refinement: the band's consumers use per-ray valuations
([[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]) rather than global
p^2-density.
