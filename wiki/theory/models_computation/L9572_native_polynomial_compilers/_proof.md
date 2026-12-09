---
name: theory/models_computation/L9572_native_polynomial_compilers/_proof
desc: "Universal integer polynomial compilers into all native seven-step/five-odd words have least positive multiplier 17."
tags: []
sources: []
created: 2026-10-28T20:18:16Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L9572_native_polynomial_compilers/_proof

***

Put p=243, q=128, r=p/q. Inputs obey
qg'=pg+106+epsilon, epsilon in {0,1}, with both exact native guards.
A native output word is a literal shortcut parity word, with its complete
guard, affine offset and endpoint retained.

For a fixed word of n shortcut steps, integrality of its composed endpoint
(3^k x+B)/2^n is equivalent to all its intermediate parity guards.
Indeed the word has a unique source residue modulo 2^n: reduce the
endpoint congruence modulo two to recover the first parity, then
divide the first affine step and repeat. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This justifies using exact
offsets to recognize native words throughout the proof.

## A comparison orbit

Let B be the offsets of all 21 native seven-step/five-odd words. Exact
composition gives

    B = {211,227,251,259,283,287,319,331,341,367,373,
         421,422,439,454,493,502,574,601,682,844}.

For any infinite GE_bin chain, define

    y_j = 17 g_j + 12.

Then

    128 y_(j+1) = 243 y_j + 422 + 17 epsilon_j.

The two offsets are the exact native words

    epsilon=0: 0111110, offset 422;
    epsilon=1: 1100111, offset 439.

Integrality of the endpoints gives the unique required parity residue
modulo 128, so all seven guards hold. For g>0, y>0 and
y < x=36g+31. An infinite input gives an infinite divergent positive
output. Its completion is 17 times the completion C of g.

This is a comparison-orbit reduction, not
GE_bin exclusion. The output grammar differs from the input. It rules out
a globally least divergent integer starting on the normalized GE_bin
lattice with an infinite GE_bin code; it does not rule out such a code at
some other divergent integer. Repeating the reduction would require a
closure theorem that has not been supplied. No inference from a smaller
source in a different class to a contradiction is made.

## Complete polynomial classification

Consider w_j=sum_i c_i g_(j+i)+d, with finitely many integer coefficients,
i>=0, d an integer, and positive completion multiplier F(r), where
F(X)=sum c_i X^i. Require a valid output word from B for every binary input
and at every index. Its offset must be

    106 sum c_i - 115 d + sum c_i epsilon_(j+i).       (8.1)

All finite binary choices have native positive realizers. Thus the complete
translated subset-sum cube in (8.1) must lie in B. This gives a finite
certificate for an arbitrary polynomial degree, as follows.

Replace each negative coefficient by its positive magnitude and shift the
cube's minimum. Every magnitude is at most 844-211=633. Starting at each
element of B, append nondecreasing positive weights only when translating
every existing vertex by that weight stays in B. The exact enumeration has
210 one-weight cubes, 65 two-weight cubes, and no three-weight cube.
This includes repeated weights; it does not assume all vertices distinct.
Every larger cube contains a three-weight cube, so there are at most two
nonzero coefficients, irrespective of their positions.

Imposing the integer constant in (8.1) leaves precisely these twelve
single-coefficient choices (c,d):

    (17,12), (26,21), (32,27), (36,31), (39,32), (48,41),
    (54,47), (58,51), (72,62), (81,71), (87,77), (91,81).

It also leaves six two-coefficient choices, with the positive and negative
coefficients placed at distinct indices:

| Positive coefficient | Negative coefficient | d | Least positive F(r) |
| --- | --- | --- | --- |
| 90 | -32 | 51 | 117/4 |
| 171 | -80 | 81 | 153/8 |
| 80 | -54 | 21 | 783/8 |
| 152 | -135 | 12 | 2457/16 |
| 135 | -48 | 77 | 351/8 |
| 120 | -81 | 32 | 2349/16 |

These minima are analytic over all possible index gaps, not extrapolated
from a degree cutoff. Factor out r to the smaller index. In each row,
positive/absolute-negative < r^2. A later negative term can therefore give
a positive value only at gap one; a later positive term is increasing with
the gap and is minimized at gap one. A common forward shift only increases
the positive multiplier. There is no constant positive compiler.

Consequently every such universal integer polynomial compiler has

    F(r) >= 17,

with equality attained by 17g+12. Allowing the full native profile has
created a genuine smaller comparison orbit, but this entire polynomial
class cannot give arbitrarily small output completions.

The
certificate class uses every input word and has integer coefficients and
nonnegative indices. It does not cover source-dependent domains, rational
coefficients, negative indices with a paid past, or varying output clocks.

The exhaustive finite cube computation is reconstructed by
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|the exact evidence]].
Its recursion starts at each possible minimum offset and appends every
nondecreasing positive weight whose translated vertices remain in the
alphabet. Any cube admits this ordering, including repeated weights, so
the recursion is exhaustive. The integer congruence in (8.1) is checked
for every sign choice. These finite checks, together with the index-gap
argument above, prove the all-degree assertion.

The proof uses all binary input cylinders; every finite one has positive
integer realizers. It therefore does not cover source-dependent input
languages. The different output grammar prevents an iterative
least-source contradiction. The control cycles remain untouched.
