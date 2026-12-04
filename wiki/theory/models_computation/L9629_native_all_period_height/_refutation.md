---
name: theory/models_computation/L9629_native_all_period_height/_refutation
title: "Argument for L9629"
desc: "native high-density source data do not force descent at any period."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9629

***

Take d=233 and the source word 0101011011011. Its complete phases are

    6418,3209,4930,2465,3814,1907,2977,4582,2291,3553,5446,2723,4201.

They are distinct, so p=13,k=8 is the least signature. Its minimum
1907 exceeds 233 and its maximum 6418 is below 8192. The word numerator
is 44926 and D=1631, giving D/gcd(D,44926)=233. The phases have gcd 1.
Thus even the primitive-conductor and small-maximum hypotheses hold.

Construct the exact functional graph on every integer 1 through 6417,
using x/2 for even x and (3*x+233)/2 for odd x; edges leaving this set
are exits. There are 5308 internal edges. Mark a path until it exits,
joins an already marked path or repeats within its own active path.
Every unmarked vertex starts a new path, so every possible confined
cycle is found, irrespective of its displayed period. The evidence
checks coverage of all 6417 vertices, all affine closure equations and
every phase. Exactly two cycles occur:

| Minimum | Maximum | Least period | Odd count | Phase gcd |
| ---: | ---: | ---: | ---: | ---: |
| 233 | 466 | 2 | 1 | 233 |
| 5 | 1792 | 107 | 48 | 1 |

Neither has p_prime<2*k_prime. The long word at its minimum is

    10011101010111010100101011000110010011100100010010111010010110011000101000011011110000000011110110010000000

Repeating a cycle preserves p_prime/k_prime, so allowing nonprimitive
displayed words does not evade the exhaustive graph. This refutes the
native supplier for every period, rather than only a fixed or doubled
signature. It is not a nonterminal unit cycle and does not refute L526.

The same graph below height 1792 contains only {233,466}. The centred
source seed (3209+233)/2-233=1488 reaches the long cycle after a
16-step transient. Its success repairs a fixed-period obstruction but
cannot supply the required unit nonterminal shape. This distinction is
why full unit closure must enter any repaired existence argument.
