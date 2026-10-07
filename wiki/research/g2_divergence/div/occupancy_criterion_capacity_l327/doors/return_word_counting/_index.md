---
name: research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/return_word_counting
desc: |
  Walled door: cap block occupancy by counting same-block returns
  per gap-g word class and summing over g. Per-gap residue pins
  give 2^{j-cg} classes, but the g-sum returns O(2^j) -- capacity
  order with a worse constant; short gaps dominate. And it is a
  counting argument, so L327(c)'s ceiling applies independently.
  Retriable outside: non-counting consumption of the same pins
  (contraction across chained returns).
tags: []
sources: []
status: walled
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T20:06:02Z
---

# research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/return_word_counting

[[research/g2_divergence/div/occupancy_criterion_capacity_l327/doors/_index|..]]

***

**Status: walled.**

**The approach.** Bound V_j by counting RETURNS: an orbit revisiting
block B_j after a gap of g odd steps has its return entry pinned to a
residue class whose modulus grows with g (the return-gap pin
2^{E+1} > 3^g -- the entry pair agrees mod 2^E with
E >= floor(g log2 3)). Counting the possible gap-g return words and
summing over g looked like a route to a sub-capacity occupancy bound:
each extra gap step shrinks the class count by a factor 2^c.

**The wall, in two independent layers.** (1) THE COMPUTATION: per-gap
pins give on the order of 2^{j-cg} admissible classes at gap g
(c = log2 3 - 1 in the exponent shape), but summing the geometric
series over g >= 1 returns order 2^j -- capacity order with a WORSE
constant than the trivial count. Short gaps dominate the sum, and
short gaps are exactly where the pin is weakest; the mechanism gains
nothing at the aggregate level. (2) THE CEILING: return-word counting
is a counting argument over value/word classes, so the parent's
structural localization (clause (c), see [_proof.md](../../../../../../theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof.md))
applies independently of the computation: any counting mechanism
whose output is a per-block class count of constant density cannot
reach summability. Either layer alone walls the route as a closer.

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
