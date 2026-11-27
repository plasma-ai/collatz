---
name: theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_proof
desc: "Proof of L8232, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_proof

***

An inverse path from 17 under S uses p->2p or p->(2p+1)/3,
with the latter permitted only at p=1 mod3. Every integer below 17
has an actual S-orbit into either the fixed point 1 or the cycle
5->7->10->5; the finite traces are checked in the evidence.
Also 18->9->13->19->28->14->7, so 18 is excluded. Every p in
the basin under consideration is therefore at least 17 and is not 18.

Define

    F(p)=floor(4 log_(3/2)(p-1)).

Equivalently, it is the largest integer h for which
3^h<=(p-1)^4 2^h; no approximate logarithm is needed. F(17)=27.

For q=(2p+1)/3, the identity q-1=(2/3)(p-1) gives
F(q)-F(p)=-4 exactly. For p>=33,

    (2p-1)/(p-1) <= 65/32,
    65^4 * 2^7 <= 3^7 * 32^4,

so F(2p)-F(p)<=7. For p=17,...,32 the values of F(p) are

    27,27,28,29,29,30,30,30,31,31,32,32,32,33,33,33,

and the doubling increments are all 7 except the value 8 at p=18.
That point has already been excluded by its orbit.

Telescoping along any inverse path from 17 to p now yields
F(p)-27<=7E-4k. The left side is nonnegative, proving 7E>=4k.
The cycle

    17,25,37,55,82,41,61,91,136,68,34,17

has seven odd and four even steps, so its repetitions attain equality.
This proof does not assume that every positive integer enters that cycle;
the other cycles are explicitly retained.

The finite table and the rational tail inequality are the finite
certificates used in the proof. Additional sampled edges are only
calibration.
