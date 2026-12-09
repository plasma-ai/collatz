---
name: theory/g2_divergence/L12998_bounded_defect_h2_controls/_proof
title: "Block identities and positive convergent lifts"
desc: "Exact prefix expansion and a primitive-root lift prove the bounded-defect control construction."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Block identities and positive convergent lifts

This is an author-recorded proof of
[[theory/g2_divergence/L12998_bounded_defect_h2_controls/_index|L12998]].
A formal parity block means composition of the two affine rules
x/2 and(3x+1)/2 according to its specified bits. Ordinary realization
is asserted separately and proved below.

## Expanding blocks

The block110 maps x to(9x+5)/8, so in z=x+5 it maps z to9z/8.
The block10 maps x to(3x+1)/4, hence z to3z/4+3/2. Consequently
(110)^a10 maps z to

    z -> (3/4)(9/8)^a z+3/2.

For a=3,4 the multipliers exceed1. Converting back to x gives the
two maps in the statement. At each intermediate prefix before the final
10 the slope is(9/8)^r times one of1,3/2,9/4, with the relevant
nonnegative integer r; at the last two prefixes it is(9/8)^a times
3/2 or3/4. All slopes are at least1, and all nonempty prefixes
have positive affine constant. Therefore each takes every positive x
strictly above its block-start value. A concatenation stays above its
original positive value throughout.

The extra10 interrupts the pure110 repetition. There are at most four
consecutive110 units between such interruptions. In particular a run
of five110 units would cross a10-to-next-block boundary, where the
bits disagree with a period-three110 word. All odd runs have length
at most2, including every block junction. Every infinite word has
infinitely many depth-two starts, each full pd because all future run
depths are at most2.

Each complete block multiplies the homogeneous factor P by at least
2187/2048>1, and each block has length at most14. Every intrablock
homogeneous prefix factor is at least1. Thus P grows exponentially
with word length. The increments of C_t/3^(s_t) at odd steps are
1/(3P_t). Their sum is finite by a geometric bound block by block.
This proves the formal finite real-carry assertion. It does not
establish an ordinary positive address for the infinite word.

## Actual positive sources for every finite concatenation

Let w be a nonempty finite concatenation, with affine map
(3^O x+C)/2^L. Its last odd step contributes a power of2 to C
with no later odd factor3, so C is prime to3. The element2 has order
2*3^(O-1) modulo3^O. One elementary proof starts from4=1+3 and
uses the binomial expansion inductively to obtain

    v3(4^(3^k)-1)=k+1.

Together with the nontrivial order of2 modulo3, this gives the
stated order, equal to the number of units. Hence choose L+h in
the exponent class satisfying2^(L+h)=C modulo3^O. Adding arbitrary
multiples of2*3^(O-1) ensures h>=2 and2^(L+h)>C, and makes

    n=(2^(L+h)-C)/3^O

an arbitrarily large positive integer. Its total affine numerator is
divisible by2^L. For a fixed length-L word, this is exactly its unique
residue class modulo2^L, since3^O is odd. Equivalently, the usual
one-bit induction gives the parity-word bijection. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus this integer
n follows precisely w and reaches2^h, not merely the same formal
affine endpoint under a different word.

The endpoint then halves to1 and enters the1,2 cycle. The last bit of
w is0, so no odd run is extended across the joining point. Every
depth is at most2, the initial two bits are11, and the third is0.
The initial depth is therefore2 and its whole-future pd inequality
d_{t+j}<=d_t+2j/3 holds. The eventual cycle also gives an infinite
bounded-depth full-pd subsequence, so the complete ordinary orbit is H2.
The prefix expansion already proved gives X_j>n for1<=j<=L.

## Verification record and failure scope

The proof is author-recorded and has no independent verification tier.
The exact checker tests A,B,AB,ABBA,A^8; it finds h=1122 and8412
for A and B and replays their actual integer prefixes. For larger
exponents it checks the integer-source congruence and positivity
symbolically, without allocating the enormous source. The modular
proof above supplies the bridge to actual parity and the halving tail.

These are convergent sources: full H2 and an arbitrarily long expanding
prefix can coexist with later convergence. Those finite conditions
therefore do not certify global leastness among divergent H2 sources.
The formal construction also shows that formal H2 and real completion
do not force arbitrarily long pure110 stretches. These facts do not
refute a source-dependent finite-extension theorem from
the full hypothetical divergent H2 source. The construction uses the
three-map equations explicitly and makes no exclusion claim for
signed-three cycles or native-five orbits.
