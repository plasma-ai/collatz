---
name: research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/packing_as_closer
desc: |
  Walled door: pure packing / congruence sieving at ANY modulus as
  the sole closing mechanism for the DIV floor. Walled by L327(c)
  structural localization: sieves cap per-block density at a
  constant, the floor needs summable density. Sieves-for-prices
  remain fully alive (L326); the retriable frontier is cross-scale
  coupling -- caps that decay in j.
tags: []
sources: []
status: walled
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T21:06:34Z
---

# research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/packing_as_closer

[[research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/_index|..]]

***

**Status: walled.**

**The approach.** Close the reciprocal-sum floor by value-multiset
packing alone: find a congruence sieve (mod 3, mod 9/27
successor-pairs, or any deeper modulus) whose per-block admissible
count is so small that sum_j V_j/2^j converges for every orbit
obeying the sieve. The mod-3 instance already cuts the packing cap's
log rate by 1/3
([[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] --
the constants-side product of this approach), which made deeper
sieving look like a path to the floor.

**The wall.** This cannot work, because of the structural
localization proved in the parent claim's (c): for any fixed modulus
q and any nonempty allowed residue set S, every dyadic block retains
at least |S|(2^j/q - 1) admissible integers -- a constant fraction.
The best occupancy bound any fixed-modulus sieve can produce is
V_j <= c 2^j + O(1) with c > 0 constant, and non-summable occupancy
(V_j ~ 2^j/j on average, or bounded-fraction occupancy on sparse
scales) lives comfortably under every such cap. The gap between what
sieves give (constant density) and what the floor needs (summable
density) is structural, not quantitative: no modulus depth crosses
it. The walling is a two-line capacity computation -- see the parent
[_proof.md](../../../../../../theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof.md), clause (c).

**What remains alive (the boundary of the wall).** Two things, exactly. (1)
Sieves for PRICES: constants and extremal minima feed every counting route's
arithmetic; L326's cap and the dormant mod-9/27 deepening (the
[[research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve/_index|mod9_27_successor_sieve]]
door) are consumable instruments, just never closers. (2) CROSS-SCALE COUPLING:
any mechanism producing per-block caps that DECAY in j -- necessarily reading
orbit structure beyond the value multiset (run chaining, growing-modulus
pinning) -- is outside this wall's scope; the live attack of that shape is the
chain-pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]. A
sieve-shaped proposal claiming closure must arrive with the cross-scale
mechanism that makes density decay; packing alone mathematically cannot. The
floor itself holds through the Garcia-Tal import
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0); this
wall concerns only the internal floor program's own route.
