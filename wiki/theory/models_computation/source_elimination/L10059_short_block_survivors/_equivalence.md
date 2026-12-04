---
name: theory/models_computation/source_elimination/L10059_short_block_survivors/_equivalence
desc: "GE_9_8: the open ordinary-positive block-survivor exclusion, with an exact stopped-ceiling correspondence."
tags: []
sources: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:13:47Z
---

# theory/models_computation/source_elimination/L10059_short_block_survivors/_equivalence

***

Let T be the shortcut 3x+1 map. Composing each word gives:

| word | native map | source residue modulo 8 |
| --- | --- | ---: |
| 110 | (9x+5)/8 | 3 |
| 101 | (9x+7)/8 | 1 |

For a word of length l with k odd letters and constant C, final
integrality of (3^k*x+C)/2^l fixes exactly one source residue modulo 2^l.
Reducing successively modulo lower powers shows all intermediate letters
are integral and have the prescribed parity. This proves the native
residues; the evidence also checks all 8 residues independently.

Every continuing boundary has the common native prefix 1, which
forces x=1 modulo 2. Therefore write

    x=2u-5.

Substitution in the two block maps yields respectively

    u'=9u/8,          u'=(9u+1)/8.

The first branch is integral precisely when u=0 modulo 8; the second
precisely when u=7 modulo 8. In either case it is ceil(9u/8).
An infinite positive native trajectory supplies integral u at every block
boundary and hence an infinite stopped-map survivor.

Conversely a positive stopped-map survivor u lies in one of these two
residues. The corresponding x=2u-5 is positive: the smallest
positive permitted coordinate is 7, and 2*7-5>0.
The displayed native residue or direct affine substitution forces every
letter of its branch. The endpoint is again 2u'-5. Iteration
therefore gives an actual infinite native trajectory of one ordinary
positive integer, proving the converse without a freely chosen lift.

Each block map has slope 9/8>1 and positive constant, and each allowed
ceiling step strictly increases positive u. Thus Collatz termination would
exclude these survivors. Expansion excludes positive periodic cycles of
the stopped map; it does not exclude an unbounded positive aperiodic orbit.
No assertion about such an orbit is inferred from finite native words.

The external reference is used only for its definition of the general
stopped approximate-multiplication problem, Section 1, equation (1.1),
pp. 1837–1838. No unexamined Z-number transfer or other exclusion theorem
is consumed. This coordinate calculation is specific to the coefficient
and sign of 3x+1. It is not a proof of termination for 3x-1 or 5x+1;
the full positive control cycles remain in the shared evidence.
