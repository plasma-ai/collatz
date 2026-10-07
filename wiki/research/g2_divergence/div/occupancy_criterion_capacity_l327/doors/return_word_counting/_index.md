---
name: research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/return_word_counting
desc: |
  Walled door: cap block occupancy by counting same-block returns
  per gap-g word class and summing over g. Per-gap residue pins
  give 2^{j-cg} classes, but the g-sum returns O(2^j) -- capacity
  order with a worse constant; short gaps dominate. A count of
  constant density hits L327(c)'s ceiling: it never sums.
  Retriable outside: non-counting consumption of the same pins
  (contraction across chained returns).
tags: []
sources: []
status: walled
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T21:07:53Z
---

# research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/return_word_counting

[[research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/_index|..]]

***

**Status: walled.** On 2026-10-07 layer (2) below was corrected: L327(c)'s
localization reaches this route through the constant-density count that
layer (1) computes, not independently of it.

**The approach.** Bound V_j by counting RETURNS: an orbit revisiting
block B_j after a gap of g odd steps has its return entry pinned to a
residue class whose modulus grows with g (the return-gap pin
2^{E+1} > 3^g, filed as
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]](i) --
the entry pair agrees mod 2^E with
E >= floor(g log2 3)). Counting the possible gap-g return words and
summing over g looked like a route to a sub-capacity occupancy bound:
each extra gap step shrinks the class count by a factor 2^c.

**The wall, in two layers.** (1) THE COMPUTATION: per-gap
pins give on the order of 2^{j-cg} admissible classes at gap g
(c = log2 3 - 1 in the exponent shape), but summing the geometric
series over g >= 1 returns order 2^j -- capacity order with a WORSE
constant than the trivial count. Short gaps dominate the sum, and
short gaps are exactly where the pin is weakest; the mechanism gains
nothing at the aggregate level. (2) THE CEILING: the parent's
structural localization (clause (c), see [_proof.md](../../../../../../theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof.md))
proves that a per-block cap of constant density can never imply
summability. As proved there it covers value-multiset sieves at a
fixed modulus; the return pins read gap words and their moduli grow
with g, so the ceiling reaches this route only through the
constant-density count of layer (1). Together the two layers wall the
route as a closer.

**What remains alive (the boundary of the wall).** The PINS
themselves are sound and consumable -- what is walled is spending
them on a class COUNT. The retriable direction is consuming the same
return-gap pins in a non-counting mechanism: contraction across
CHAINED returns, where the joint class count of consecutive entry
pairs would grow strictly slower than the product of single counts.
That is precisely the live chain-pinning question carried as the
spray_chain_pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
-- this door's reopening condition and that door's open question are
the same object viewed from the two claims. A reopening here must convert
per-gap pins into a summable-density OCCUPANCY bound (the shape
clause (a) of the parent consumes), not a class count.
