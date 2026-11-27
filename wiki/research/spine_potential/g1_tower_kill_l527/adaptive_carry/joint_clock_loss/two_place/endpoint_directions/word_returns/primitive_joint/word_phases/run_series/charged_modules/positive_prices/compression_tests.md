---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/compression_tests
desc: "All declared isotropic choices give finite gains, but adding new full-word coordinates does not give a growing margin in the tested spans."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/compression_tests

***

The non-greedy test keeps all declared binary choices; the growing-coordinate test inserts new complete-word support. Both remain finite controls.


The remaining unrefuted repair uses the common positive pencil
`H(M)=MA+B` and full source class rho modulo 2^K. A row lattice B_0
at valuation V must make both

    B_0 H(rho) B_0^t,  B_0 (2^K A) B_0^t

entrywise divisible by 2^V. Reduce both scaled pairings modulo two.
Enumerate **all inclusion-maximal** common totally isotropic subspaces,
not just a greedy maximal subspace or a largest dimension. The integer
preimage of a subspace of dimension d has index 2^(n-d). Each child
is checked to gain the promised bit. Equal row lattices are merged by
exact row HNF. Thus all choices in each declared finite lift window are
retained, with every index charged.

At an endpoint, exact Gram reduction supplies a basis. The declared
real selector tests every basis row, every pairwise sum/difference, and
every two-row compression. This is **not** exhaustive over all integer
compressions. For each selected polynomial, divide its full content,
including its odd part, and separately compute the exact fixed divisor
on the original source class. A degree-k determinant retains
`max(0,kV-v2(content))` as its guaranteed divisor. Candidate comparisons
use integer powers, not rounded logarithms.

The full lift from the identity was exhausted at n=2,3 through
`V=max(t0+8,K+floor(K/4))`. The smallest negative square-root case,
n=2, therefore received the complete prescribed finite choice test.
At n=6, all three levels after the fixed initial target
lattice were exhausted. Its earlier greedy segment is fixed and fully
paid; no exhaustive claim about that earlier segment is made.

| Word | n | K | Lift window | Terminal lattices | Best guaranteed margin/degree | Greedy in the same window |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Ladder | 2 | 22 | 17 to 27 | 1 | 2.388673 | 2.388673 |
| Thue--Morse | 2 | 24 | 20 to 30 | 1 | 1.803607 | 1.803607 |
| Square root | 2 | 33 | 27 to 41 | 1 | -0.357552 | -0.357552 |
| Ladder | 3 | 41 | 32 to 51 | 1 | 7.300138 | 7.300138 |
| Thue--Morse | 3 | 44 | 36 to 55 | 1 | 1.803607 | 1.803607 |
| Square root | 3 | 78 | 65 to 97 | 1 | -0.357552 | -0.357552 |
| Ladder | 6 | 196 | 196 to 199 | 1 | 12.748561 | 12.748561 |
| Thue--Morse | 6 | 248 | 248 to 251 | 147 | 2.868718 | 1.803607 |
| Square root | 6 | 389 | 389 to 392 | 615 | -0.534864 | -2.534864 |

The n=6 Thue--Morse terminal state counts are 3,39,147; the square-root
counts are 15,687,615. A merger is an equality of full lattices, not a
beam cutoff. No state cap was reached.

The new Thue--Morse winner is particularly transparent:

    P(M)=9827+1138643 M,  H=1148470,
    V=251, lattice index=2^66,
    raw content=81*2^228,  guaranteed nu=23, exact nu=23.

It is strictly positive on positive sources. The binary divisibility
holds on the retained full-word source class; no claim is made on a
different M. Its paid margin is `23-log2(1148470)=2.868718...`, greater
also than the earlier 2.303607... exact margin of the small quadratic.
This is a valid finite improvement from a different direction, not an
asymptotic estimate and not an improvement over the endpoint-only
source-location controls.

The n=6 square-root winner is

    P(M)=21964929+6038031458 M+282429536481 M^2,
    H=288489532868, lattice index=2^98,
    raw content=81*2^747, guaranteed nu=exact nu=37.

Its margin is `(37-log2 H)/2=-0.534864...`. Every displayed height,
content, compressor and source residue is retained in the exact output.

### Extension test

Padding a winning compression by zero coordinates in a larger nested
positive section only multiplies its raw polynomial by a common power
of two, which full primitive reduction removes. More generally, if an
integer polynomial has exact fixed divisor nu<K on rho modulo 2^K,
then every extending source class has the same fixed divisor: polynomial
values agree modulo 2^K, and a value of valuation nu stays so.

The three n=6 winners all have nu<K. `winner_extensions.py` checks their
unchanged primitive polynomials on the longest available compatible
prefixes; all margins stay constant. Therefore the finite gain requires
genuinely new directions to become a cofinal supplier. This is an exact
test of the simplest continuation of the winner, not a barrier to other
directions.

**Standing:** the exhaustive finite choice construction and its results
are proved/checked at author scope. GAP 5-shape remains open. The
non-greedy improvement invalidates a premature closure based on the old
greedy table; the negative small cases do not close the repair either.

## Added word coordinates

The growing-coordinate test retains the selected
one- or two-row compressor, pads it into the next common positive Hankel
section, and adds that section's newest coordinate. The resulting span
has dimension two or three. It retains all maximal common isotropic
subspaces and exact HNF identifications through

    V=max(t0+16, E+floor(K/4)),

where t0 is the initial common entry valuation and E is the complete
prefix's denominator-clearing exponent. Every fourth bit and the two
endpoints are priced by the specified exact real Gram
row/pair selector. Each candidate retains its structural lower divisor,
full content, exact uniform divisor, and full ambient compressor. The
old candidate is retained as a comparison. Candidate comparisons use
exact integer powers. This is all choices in the declared lift windows;
it is not all integer compressions, all pricing bits, or all ambient
directions. The cap of 512 lift states was never reached.

| word | new ambient sizes | terminal K | best price after new directions |
| --- | --- | --- | --- |
| ladder | 7,8,9,10 | 286,337,392,451 | 12.748561 at every size |
| Thue--Morse | 7,8,9,10 | 296,404,464,596 | 2.868718 at every size |
| slow square-root | 7,8,9,10 | 480,702,943,1141 | -0.357552 at every size |

The last row replaces the degree-two winner by the already known
primitive form 81M+1, with nu=6 and H=82. It is a finite improvement over
the carried degree-two candidate, not a new growing family. The ladder
and Thue--Morse winners stay exactly those in the non-greedy test. The largest
frontier had three lattices. The full original source remains unchanged
within each word; all new shallow or deep letters needed for the new
Hankel coordinate are included before rho and K are computed.

This first test makes the attempted repair more than padding, but does
not prove that adding several coordinates together, retaining more old
directions, or using a different selector cannot help. The theorem in
L12070, unlike this finite search, covers all positive coefficients.
