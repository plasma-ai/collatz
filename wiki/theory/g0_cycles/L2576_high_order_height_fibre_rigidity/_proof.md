---
name: theory/g0_cycles/L2576_high_order_height_fibre_rigidity/_proof
desc: "For coprime counts, multiplicative order greater than twice the height span forces equal translated height-residue multisets to be rotations."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2576_high_order_height_fibre_rigidity/_proof

***

See [[research/g0_cycles/higher_support_literal_descent/source_rules/height_codes|the height representation and high-order rigidity proof]] for the full derivation and tested additive escape.

For any proper cyclic r-entry arc, its exponent sum s lies between r and A-(K-r). Its height difference A*r-K*s therefore lies between -(K-r)*(A-K) and r*(A-K). Every height set has diameter at most L=(K-1)*(A-K). Heights are distinct since h_j=A*j modulo K and A is invertible modulo K.

If o>2L, the residues fit in an arc of length at most L on the circle of circumference o. Its complementary gap is longer than o/2 and is the unique such gap. Cutting there recovers the integer height set up to translation. Equal translated residue multisets therefore give equal translated integer sets. Each residue modulo K occurs once and determines its index j through A*j; translating the set shifts those indices cyclically. Finally w_j=(A+h_j-h_(j+1))/K reconstructs the word, up to that cyclic rotation.

The carry representation follows from g^K=2^(-1) and g^A=m^(-1). Equality of the corresponding sums of powers does not require multiset equality. The linked additive eight-source example passes between different fibres and shows why the theorem is not an obstruction to all native descent.
