---
name: theory/models_computation/L11870_strict_mixed_difference_extension/_proof
desc: "A nine-digit native word admits an order-zero/one mixture at a fixed endpoint while strict separators exclude every individual finite-difference order there; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11870_strict_mixed_difference_extension/_proof

***

**Standing.** Author-recorded, with no independent verification.

A pure-order filter c=(x-1)^q p of degree at most four requires
0<=q<=4 and p supported on j=0,...,4-q. Constancy is equivalent to
the nonnegative combination of columns

    Q^q_j=(Delta^(q+1)e_(i+j))_(0<=i<4)

being zero. The following integer rows have strictly positive products
with every available column:

| q | Separating row | Column products in increasing j |
| --- | --- | --- |
| 0 | (4,5,2,3) | (2,1,1,1,1) |
| 1 | (-14,-18,-9,-11) | (1,1,1,1) |
| 2 | (2,0,-3,2) | (3,3,3) |
| 3 | (0,-6,0,11) | (20,20) |
| 4 | (-1,0,0,0) | (15) |

Pairing any proposed nonzero nonnegative combination with its row gives
a strictly positive number. This proves nonexistence, even for real p.

Direct substitution gives c*e=1 at all five starts for
c=x^4+x^2-1. Its displayed order-zero/one decomposition has

    M=7/4,       E=3/4,       C=7649/4096,       E/M=3/7.

Thus K_0>=1 discharges the weighted positivity threshold in
[[theory/models_computation/L11868_mixed_native_difference_price/_index|L11868]].
Its bound is (8^5-6)/C-1=134185503/7649. Replaying the nine
literal divisions from 83822471 gives endpoint 241954199 and
Z=A_0+1=156532736, a positive multiple of 8^5. The evidence
reconstructs the cylinder independently and checks every division.

This is strict extension at the same length and endpoint. It makes no
comparison between infinite coverage classes after changing lengths,
support or endpoints. The shorter word 1010111 also blocks every pure
order fitting m=4, but is not needed for the mixed-extension claim.
