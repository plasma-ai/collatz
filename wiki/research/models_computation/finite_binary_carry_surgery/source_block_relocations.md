---
name: research/models_computation/finite_binary_carry_surgery/source_block_relocations
title: "Source block moments and simultaneous relocations"
desc: "A cyclic moment excludes equal-type swaps through arbitrary layers; complete finite classes distinguish three nonempty-block exchanges, two relocations, and necessary type change."
tags: []
sources: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:30:00Z
---

# Source block moments and simultaneous relocations

***

This construction edits factors of the entire source parity word and
checks the final word's integer closure and full maximum. Formal intermediate
words may be rational. They are not asserted to be finite integer diagrams
or admissible edges of the integer seam graph.

## Exact invariant and defect

[[theory/models_computation/L5215_cyclic_block_moment/_index|L5215 proves the cyclic position invariant]]
S(w)=sum_i i*w_i modulo gcd(p,k) for swaps of equal-length blocks with
equal odd count. It survives any number of layers and cyclic cuts. For
equal-type words, their moment difference after q copies is q times
the original difference, while the modulus becomes q*gcd(p,k).

For source factors P U R V S, exchanging U,V changes the unit numerator by

    a_S q_P [b_V(a_U a_R-q_R q_U)-b_U(a_V a_R-q_R q_V)
               +b_R(a_U q_V-a_V q_U)].

At offset s where the source is integer, the entire unpaid modulus is
D/gcd(D,s). It must divide this defect. The source determines the
factors; their residues are not independent choices. Every final phase
bound remains a separate requirement.

If U,V are balanced of lengths 2h_U,2h_V, the moment change is
(h_V-h_U)E_R. Unequal lengths can escape the invariant. An empty U
gives relocation of V past R, with defect

    a_S q_P [b_V(a_R-q_R)+b_R(q_V-a_V)].

## An obstruction through arbitrary layers and windings

At offset 13, source 131 has type (24,15), maximum 2786 and word

    111100111111011011010000,  S=136=1 mod 3.

The complete actual functional graph below 2786 contains cycles
(minimum,maximum,period,odd count)

    (1,8,4,1), (13,26,2,1),
    (211,1688,8,5), (227,1202,8,5), (251,1004,8,5),
    (259,1364,8,5), (283,986,8,5), (287,1148,8,5),
    (319,842,8,5).

Only the seven period 8 cycles have ratio 5/8. Each repeated three times
has moment 0 modulo 3. A literal closed output repeats a single primitive
actual cycle. Therefore no number of equal-type balanced-block swaps,
even after arbitrary source repetition, produces any smaller integer
output here. Rational intermediate words do not evade the moment.
This is a complete finite height obstruction, not a unit-cycle theorem.

## Unequal lengths: three nonempty-block exchanges

Allow all disjoint nonempty balanced factors at every cyclic cut, with
unequal lengths permitted. The source has 220 distinct one-layer neighbor
necklaces. The complete set reachable in at most two layers contains 20,046
necklaces including the source, and none yields a smaller positive integer
cycle at offset 13. No intermediate-integrality or intermediate-height
restriction was imposed in this exclusion.

Three layers succeed. Normalize each output to its least cyclic rotation.
A cut rotates left; arcs (i,j,u,v) mean the disjoint half-open intervals
[i,j) and[u,v) in that rotated word.

| Word | Operation from preceding word | Fixed input at offset 13 | Complete maximum |
| --- | --- | --- | --- |
| 000011110011111101101101 | original | 2096 | 2786 |
| 000011111101100011111101 | cut 0, arcs (0,8,18,20) | 370954928/186793 | 492987698/186793 |
| 000111001111100011111101 | cut 3, arcs (6,8,10,24) | 338044952/186793 | 449107730/186793 |
| 000111110001111100011111 | cut 0, arcs (0,6,21,23) | 1688 | 1688 |

The final word is three copies of the literal cycle through 211. Every
displayed rational maximum decreases. The source and final unit conductors
are 13; both intermediates have unit conductor 2428309 and denominator 186793
at offset 13. The final simultaneous edit restores integer closure at the
unchanged offset and satisfies every final height bound.

Three is the minimum number in this nonempty-block class on one source
presentation, by the complete two-layer exclusion. This does not cover
repeated presentations or empty partners.

## Empty partners: two relocations

Allowing an empty partner enlarges the complete one-layer frontier to 480
neighbor necklaces, again without any smaller integer output. Two
relocations provide the repair

    000011110011111101101101
       -- cut 0, arcs (7,7,18,20) -->
    000011110100111111011101
       -- cut 2, arcs (12,12,18,24) -->
    001111010011110100111101.

The moved balanced factors have lengths 2 and 6. The final word is three
copies of the offset 13 cycle through 227, with first value 908 and maximum 1202
below 2786. Its unit conductor is 13. Thus the enlarged class has minimum
two on this source presentation.

The intermediate has first value 473370032/186793 and maximum 629541170/186793,
which exceeds 2786. It is neither integral nor within the source height cap.
Only the composed simultaneous edit qualifies; it is not a pair of literal
integer seam moves. The three-exchange certificate provides a separate
repair with decreasing rational height at each formal stage.

The two-relocation search stops at its first valid certificate. It does
not claim a complete two-layer census for the enlarged class. The one-layer
failure is complete, and the certificate suffices for the minimum assertion.
The finite integer endpoints allow rebuilding the original finite binary
diagram; the rational intermediate words are never used as outputs.

## Same-type edits can remain insufficient at every depth

At offset 119 the source 125 has type (25,14) and maximum 2392. The complete
actual graph below 2392 has cycles

    (5,160,7,2), (7,112,7,2), (11,88,7,2),
    (23,592,39,18), (85,340,4,2), (119,238,2,1),
    (161,1960,31,18).

None has ratio 14/25. Hence no same-type whole-word edit, at any number of
layers or source copies, gives a smaller integer output. This excludes
even more than factor swaps, but does not exclude type-changing surgery.

The [[research/models_computation/finite_binary_carry_surgery/global_height_seams|global-cap seam construction]]
does descend: it consumes five source copies and emits three target 161
copies, changing type (125,70) to(93,54) while preserving excess 15. It
deletes a net 16 balanced pairs. Thus this tested repair lies outside the
same-type obstruction.

## Controls, standing and next input

The identities and finite single-exchange tests include {1,2}, both native
3x-1 controls and both native 5x+1 controls. No single exchange lowers their
integer maxima on one presentation. For the 5x+1 controls this particular
class is empty: two nonempty native-balanced blocks of minimum length 5
do not fit in period 7. No claim about repeated presentations follows.
For the 3x-1 source 17, the 372 unequal native-balanced exchanges include 12
integral results and no strict descent. Source 5 has no nontrivial exchange.

The general position-count and affine identities also hold on the controls;
they cannot by themselves exclude nonterminal cycles. All displayed
successful repairs use positive offsets different from 1. Their unchanged
offsets do not establish an unchanged unit injection theorem.

The [common evidence entry point](evidence/main.py) reconstructs the complete
bounded cycle lists, all declared move classes and every formal operation,
then checks the final literal cycles. The written invariant is author-recorded
tier 0; the finite exclusions likewise have author standing only.

The open unit selection must permit unequal lengths, simultaneous final
integrality and adaptive total type and winding. The next arithmetic
interface is the [[theory/models_computation/L5214_cyclic_gap_lattice/_index|whole source-dependent residual]],
with every final phase inequality. The tested escapes show these broader
classes survive their first tests; they do not force a successful choice.
