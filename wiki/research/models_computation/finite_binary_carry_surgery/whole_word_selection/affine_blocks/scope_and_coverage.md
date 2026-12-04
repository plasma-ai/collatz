---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scope_and_coverage
title: "Exact tail limits and the source-coverage gap"
desc: "Native resonance witnesses, an all-tail exclusion for the first map, a finite changing-offset failure, and two successful changes of affine slope."
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:40:00Z
---

# Exact tail limits and the source-coverage gap

## Native source-derived witnesses

For U=110111011101 and H_s(X)=(59X+39s)/32, the following
cycles are constructed from their source words at their smallest
positive native offsets. Both words retain that same offset.

| Source tails | Offset s | Source start | Target start | Complete maxima |
| --- | ---: | ---: | ---: | --- |
| (3) | 13085 | 32591 | 76037 | 338914 > 234586 |
| (2,3) | 149450423 | 1175459597 | 2349396335 | 12438602086 > 8919991246 |
| (2,3,3,3,3) | 692832748909902050267 | 1991954786770429295321 | 4517056550841922137011 | 31051504453378036005838 > 21967697207804340352150 |

For the third row, p=74,k=45,D=15935153224927747156141.
It has 23 dividing D but source anchor 6 modulo 23. The scalar
29/23 edit fails and the dyadic affine edit is native.

The tail sequence with nine 2s followed by fourteen 3s has type
(336,207). Its D is divisible by both 23 and 13; the source anchor
is 20 modulo 23 and 8 modulo 13. It defeats both scalar guards in
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scalar_repairs|the preceding constructions]],
while the dyadic edit remains native and strictly capped. These
compact tail inputs determine all large integers exactly; the
evidence reconstructs every phase and the repeated-word divisor.

The finite check also covers every positive closed tail word of length
at most six over {0,2,3}: 146 words, with repetitions retained.
Positivity means 2^p>3^k. This count is a test of the infinite proof
in [[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]],
not its premise.

## A fixed map does not cover every tail

For the first map the required target numerator is
B_e=36101+39*2^(7+e). The unique literal decoder accepts exactly
e=0,2,3. L9595 proves the all-tail exclusion using the remaining
numerator after a fixed fifteen-bit prefix for e>=8. Consequently
the claim that this one map works at every tail is false.

A finite repair allows the constant to change along the source while
retaining slope 59/32. For unit offset use the 17 states

    b=39+32t, -8<=t<=8,
    Y_j=(59X_j+b_j)/32.

A row from b to b' at tail e requires the exact numerator

    B=(59*32591-19683b+2^(12+e)b')/32.

It must decode to a word of length 12+e with nine ones, preserve
the common prefix's integrality and positivity for X>=1115, and
respect every phase cap. The test uses the source peak at the current
anchor, or the following anchor for expanding e<=2 blocks.

For e=0,...,8 this finite graph has no row at e=1 or e=4. Its only
common invariant state over {0,2,3} is b=39. There is no closed path
over (1,3,3), (4), (2,4), or (1,4). These exact finite failures
exclude that state set and cap rule only; they do not exclude larger
sets, other slopes, or other source decompositions.

## Changing the slope repairs the tested holes

The two-length compiler gives the following maps:

| Tails | H_s(X) | First target block | Second target block |
| --- | --- | --- | --- |
| {1,3} | (4345X-1155s)/2048 | 1001110111011 | 101110011011100 |
| {2,4} | (3769X+2109s)/2048 | 10111010101110 | 1010110011101010 |

At unit offset their native integrality and complete caps are proved
in L9595 for every source anchor X>=1115. The first map is positive
on this domain despite its negative constant. The unchanged type
pays unit nonterminality and repeated display.

Their separate native offset first tests use tails (1,3,3), offset
1170495537221, maxima 451436216681842 > 370716469103644; and
tails (2,4), offset 686321335, maxima 24618923846 > 11636101934.
These are exact examples at their own offsets. The unit inequalities
are proved separately and are not inferred by offset division.

No single map is claimed to handle arbitrary mixtures of these tail
sets. Switching maps at adjacent anchors changes the intertwining
equation and needs new matching conditions. The successful first
tests make this a live compiler repair; the remaining input is a
structural coverage theorem for one arbitrary complete unit source.

## What remains open

A hypothetical least-maximum nonterminal unit source cannot have
any of the three proved cyclic languages. It is unknown here whether
its whole arithmetic and word structure force another compiler with
the same native and height obligations. Merely forbidding these
patterns is not the target theorem.

The two mechanisms with exact open inputs are therefore the affine
compiler's source coverage and L9590's closed carry-domain
nonemptiness. Neither follows from the other. Both have source-only
successful first tests; neither finite failures nor rational
contraction is being used as a proof that a unit supplier exists.
