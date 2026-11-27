---
name: theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample/_proof
desc: "Proof of L9007."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample/_proof

***

The exact primitive chain is

    27,31,47,71,91,103,155,167,251,283,319,479,719,
    911,1367,2051,2308.

Successive word lengths are

    3,1,1,6,3,1,11,1,3,3,1,1,6,1,1,3.

Direct native iteration supplies every word. The retained checker
verifies the endpoint, exact literal parity, coefficient greater than
one, and strict inequality at every proper nonempty prefix. Hence
this is a sixteen-edge chain and D(2308)>=16 by definition.

The finite positive sum sum_(j=0)^14 8^j/j! exceeds 2309 and is
less than e^8. Thus 2 log2309<16. The other comparisons are the
integer inequalities 13^16>2309*8^16 and 8^16<2309*5^16.
This does not refute either corresponding estimate with an arbitrary
additive logarithmic constant or an arbitrary multiplicative C.
