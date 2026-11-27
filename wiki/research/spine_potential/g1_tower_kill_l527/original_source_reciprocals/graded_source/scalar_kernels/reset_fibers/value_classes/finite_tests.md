---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/finite_tests
desc: "Exact finite value-fiber bounds, complete binary-window minima, compatible-prefix controls and the remaining H1 estimate."
tags: []
sources: []
created: 2026-10-29T21:15:00Z
updated: 2026-10-29T21:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/finite_tests

***

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/full_fibers|complete value-fiber argument]] and
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/odd_dual|binary-coset argument]] have different finite constraints.
These tests keep the full integral contact kernel K_(d,s,N), its original
evaluation at C=x0+1, and every coefficient and image-content factor.
They are author computations, without independent review or a cofinal theorem.
Logarithmic decimals below are approximate diagnostics, not certified bounds.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence/_index|evidence contract]] gives the exact arithmetic and inputs.

## Full values can be cheaper than prescribed polynomial images

At C=63, (d,s,N)=(5,4,29), K has rank 16 and its complete actual-root
kernel has rank 15. The actual-value ideal is 2^34 Z. A complete integral
lift of value 2^34 has coefficient l1 norm 1024 and original image
16(X+1)^5. Its primitive image has gain 5. A lift of value 3*2^34 has norm 3072.

By comparison, the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/fiber_prices|prescribed-image certificates]] bound every lift of
(16,17,-28,-26,20,17), an image of norm 124 and value 2^34, between 125940
and 357915. They bound every lift of J*=(-15,-11,-20,-16,-4,52), an image
of norm 118 and value 3*2^34, between 146025 and 577873. These are intervals,
not exact minima. Their lower bounds do not apply to the entire value fiber.

The retained whole-value duals and integral lifts give:

| C,d,s,N | Exact value | Lower bound for full l1 lift | Upper bound |
| --- | --- | --- | --- |
| 63,5,4,29 | 2^34 | 435 | 1024 |
| 63,5,4,29 | 3*2^34 | 1305 | 3072 |
| 28,5,4,29 | 2^34 | 313 | 1819 |
| 63,7,6,54 | 2^71 | 5424805 | 21700413 |

The last cut has an intrinsic real covector proving
||S||_1>=|q|B with B>5424804 whenever f(S)=q*2^71. This covers every
nonzero integer q, not only the displayed multiples. The checker reconstructs
the complete contact span and verifies the covector on its full basis.

The unrestricted dyadic coefficient sections approach Euclidean gain suprema
approximately 35.769413,32.094206,50.224580 at the three respective cuts.
Their complete phase orders have 336,248,1194 bits. Large phase order does
not prevent relative rounding error from decaying under dyadic scaling;
neither does it give a fixed absolute coefficient allowance. The corresponding
full original-image sections approach log2(63), log2(28), log2(63), with
all primitive contents paid. These are the ordinary-integer ceilings.

## Finite centers and the binary boundary window

For the unchanged formal unit-reset source, keep K_(5,4,29) and let C_B
be its positive compatible residue modulo 2^B. Dyadic image sections have
the following exact valuation comparisons against the unchanged formal
source, resolved modulo 2^1024:

| B | Dyadic exponent h | Order at C_B | Order at the formal source |
| --- | --- | --- | --- |
| 64 | 16 | 53 | 53 |
| 64 | 32 | 69 | 67 |
| 64 | 256 | 293 | 67 |
| 96 | 32 | 69 | 69 |
| 96 | 64 | 101 | 98 |
| 96 | 256 | 293 | 100 |

Below the common precision the valuations agree. Above it, creating a high
valuation at a changing real center does not transfer to the formal source.
No sequence of these finite realizers is identified with one integer orbit.

The complete old/new degree kernels have binary value-order drops5,0,0,4
at (C,d,s,N)=(63,5,4,29),(28,5,4,29),(63,7,6,54),(28,7,6,62).
The raw value-ideal ratios are 32,1,1,16. A pure dyadic value stays in a
new binary class precisely before that drop is exhausted. Its value remains
nonzero afterward. The finite odd-part reduction from a displayed witness
allows1620 positive value fibers for the first case and four for the last;
these counts are reductions, not a claim of having solved each exact-value CVP.

## Exact optimization of complete binary classes

For C=63,d=5,s=4,N=29, the new value order is 34 and the old order 39.
Exact rational sphere enumeration of each complete binary layer gives:

| Layer h | Squared Euclidean minimum | One value divided by 2^34 | Approximate raw gain |
| --- | --- | --- | --- |
| 0 | 91476 | -1 | 25.759447 |
| 1 | 365904 | -2 | 25.759447 |
| 2 | 1463616 | -4 | 25.759447 |
| 3 | 3785893 | -984 | 26.073899 |
| 4 | 942302 | 112 | 28.077085 |

All odd value multiples are included. The final displayed representative
has coefficient l1 norm 5112 and original polynomial

    -2870-5015X+3968X^2+13294X^3+8974X^4+1793X^5.

Its content is 1 and its value at 63 is 7*2^38. Its primitive original gain
is approximately 4.573548, below the gain 5 of (X+1)^5 at the first layer.
Thus the raw coefficient optimum is not a primitive original-price optimum.

At absolute Euclidean allowance 400, the first-layer witness fits. A retained
odd-dual vector pairs integrally on the entire final-layer lattice and
half-integrally on its coset, with squared norm less than 1/(4*400^2).
Cauchy therefore excludes every final-layer representative from that budget.
This conclusion is checked from the explicit dual and full reconstructed
lattice, independently of a saved optimum or search-success flag.

At C=28,d=7,s=6,N=62, the new and old value orders are 77 and 81.
The four complete squared minima are 33622338172368130033,
121936300138475663466,476630777509914615571 and 1896782888475755828764.
Their raw gains are approximately 44.566973,44.637655,44.654283,44.657978.
A small boundary window does not itself prevent phase amortization.

The exact primal/odd-dual products are approximately 0.758106 and 0.500485
for these two controls. Formal unit-reset and half-clock inputs at
d=4,s=3,N=15 have exact primal squared minima146 and 232, and products
approximately 0.944192 and 0.881242. The determinant transference upper
prices overpay these four minima by approximately 167.476,647.847,52.923
and 57.029 bits. This tests that bound, not the impossibility of stronger
literal-source estimates.

## Safe prefix selection and controls

Eight formal fractional cuts use d=3,4,5,6, s=d-1 and N=floor(m/2)
on each of the unit-reset and half-clock sources. Every new-degree value
drop is zero. The first nonzero binary layer remains occupied, so new-degree
status is an unnecessary guard at these cuts. Nearest-plane witnesses have
raw coefficient gains per degree approximately 3.027852,4.059555,4.840195,
5.713781 and 3.027852,3.937022,4.698598,5.582441 respectively. No optimality
or all-order rate is asserted for those eight witnesses.

Each witness has its exact valuation below 512 at the compatible512-bit
ordinary center, the distinct center obtained by adding2^512, and the
unchanged formal 1024-bit extension. Every source coefficient used by the
contact is checked at both ordinary centers. On both actual fixtures,
adding2^128,2^256 or2^512 to C also preserves the full tested head and
modular evaluation row. The entire binary coset is identical, with the
unweighted coefficient metric held fixed. A source-dependent metric must
be priced again.

The positive ternary, signed ternary and quinary cycle sources have
G=1/(1-2z), G=(1+z)/(1-2z^2) and G=(1+z)/(1-8z^2), with actual
centers2,-4,4 and multipliers3,3,5 respectively. Their complete actual-value
ideals vanish and their nonzero binary value cosets are empty. Their actual
roots survive. The full source-seven parity prefix111010010001010 and
four affine banks reconstruct Delta(M)=9(M-7)/4096.

The primitive rank-one control K=Z(1,H), f(x,y)=x has an odd coset of
order two with primal minimum sqrt(1+H^2) and dual minimum
1/(2sqrt(1+H^2)). Fixed phase order alone does not bound its price.

## Consequence for the open link

Enlarging the correction space repairs the prescribed-image restriction.
Unrestricted inflation reaches a real optimum but pays growing absolute
size. Complete binary classes repair the separate search over odd multiples;
compatible-prefix selection repairs substitution beyond known precision.
The full odd-dual reduction retains its dimension loss and the exact metric.

The attempted Gram-determinant supplier still loses the H1 margin. What
remains is a lower bound on the entire projected odd class at cofinal literal
H1 cuts, or a different whole-target estimate. None of these finite tests
is an integer H1 realization, and no whole-L527 implication is closed.
