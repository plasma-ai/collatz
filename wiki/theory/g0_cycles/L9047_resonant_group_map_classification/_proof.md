---
name: theory/g0_cycles/L9047_resonant_group_map_classification/_proof
desc: "Exactly fifteen rational affine maps are literal on all resonant double-one groups of total two-count four."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9047_resonant_group_map_classification/_proof

***

Let S_n=11 2^n. Require one rational affine map (lambda,mu) to give a
same-count positive literal word for each of the eight groups
S_{n_1}...S_{n_b} with all n_i>=1 and sum n_i=4. There are exactly fifteen
such maps, with no restriction on their coefficient denominators.

The finite proof uses S_4, whose (N,D)=(1105,295), and S_1S_3, whose
(N,D)=(9145,-2465). The determinant is -5421600. There are respectively
126 and 330 possible seed targets, so every rational candidate is fixed
by one of 41580 pairs. Of them, 41560 fail S_2S_2 and five more fail
S_3S_1; the remaining fifteen pass the other four groups too. Lambda zero
is impossible because the two seed D's have opposite signs and their
target numerators must both be positive. Direct numerator-set membership,
independent of the decoding routine, reproduces the complete classification.

The five maps with denominator supported on 2 and 3 are

    (1,0), (3/2,1/2), (9/4,5/4),
    (27/16,19/16), (4/3,-1/3).

They are source rotations: identity, the prefixes 1,11,112, and the inverse
of the final 2. Hence they preserve binary rank on every cyclic group word.
Every other map has one factor five in its reduced common denominator,
unit slope numerator modulo five, and admission class one. The complete list is displayed below and independently checked by direct
numerator-set membership in the evidence.

Therefore no common rational affine dictionary on this whole grouped
alphabet gives a strict ordinary target in a boundary class other than
one modulo five. This theorem allows all rational denominators, including
higher powers of five. It does not cover a dictionary depending on the
whole source, changing state between groups, changing block counts, or
being defined on a proper source-conditioned sublanguage.


| lambda | mu | Ordinary admission modulo 5 |
| --- | --- | --- |
| 49/60 | -19/60 | 1 |
| 1 | 0 | unconditional |
| 49/40 | 1/40 | 1 |
| 41/30 | 19/30 | 1 |
| 17/15 | -2/15 | 1 |
| 51/40 | 19/40 | 1 |
| 3/2 | 1/2 | unconditional |
| 147/80 | 43/80 | 1 |
| 41/20 | 29/20 | 1 |
| 4/3 | -1/3 | unconditional |
| 17/10 | 3/10 | 1 |
| 27/16 | 19/16 | unconditional |
| 153/80 | 97/80 | 1 |
| 9/4 | 5/4 | unconditional |
| 123/40 | 107/40 | 1 |

The first derivation reconstructs a literal target from each candidate
numerator by successively removing its lowest power of two. The second
enumerates complete numerator sets and tests membership directly, without
that decoder. Both enumerate all 41580 seed pairs and require the same
fifteen maps. This is a finite exhaustion justified by the nonzero seed
determinant, not a sample of rational coefficients.

The generators include negative-D blocks. Requiring a map on all of them
is a restriction on a dictionary, not a property of every ordinary cycle.
The result does not supply an ordinary cycle in a disallowed class and
does not refute the ordinary-only complete-source supplier.
