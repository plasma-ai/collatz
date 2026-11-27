---
name: research/spine_potential/paid_excursion/arithmetic/admission/paired_blocks
desc: "Why common multiplier, extreme-carry confinement and equal-count repetition do not supply the source price."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/arithmetic/admission/paired_blocks

***

The paired-block repair avoids the two independent multipliers in the full
A/B language by grouping adjacent blocks AB or BA. It is a **restricted
necessary instance**, not a replacement claimed equivalent to positive two-branch avoidance or
L529. It is useful as a test of whether common-multiplier tools
can recover the missing ordinary-integer admission.

### Exact interface

[[theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary/_index|L9018 supplies the paired-map formulas, the tail interval and the exact carry restriction]].
With beta=27/16, the interval is I=[2/11,3/11]. AB and BA use
carries 2 and 3 and residues 10 and 7 modulo 16 respectively.
The interval alone permits carries 1 and 4 as well in a finite step;
its uniqueness result does not exclude a positive infinite path.
The claim proof includes the exact examples and the source-interface test.

### Why the interval and repetition repairs stop short

The inverse real branches are

    f_2(I)=[2/11,70/297],
    f_3(I)=[65/297,3/11],    f_c(x)=(16x+c)/27.

They overlap and their union is I. Thus the real inverse system alone
does not create a hole in I that forbids an infinite symbolic tail.
Every finite pair code has positive integer lifts and real tails in I.
The test explicitly reconstructed these lifts and their floors; this
does not provide a single ordinary integer surviving all horizons.

More generally, for a common multiplier P/Q and at least two distinct
integer carries, the smallest interval containing all symbolic tails
has width

    (c_max-c_min)/(P-Q) >=1/(P-Q) >1/P.

Consequently a spread lower bound of only 1/P cannot contradict this
min/max-carry interval. For the present pair the width is 1/11>1/27.
This is an arithmetic limit of this particular use of a spread bound,
not a prohibition of sharper digit-sensitive fractional-part arguments.
The case of a single repeated carry is already the periodic-word case.

A second proposed shortcut extends the repeated-word toll by replacing
identical pair words with words having identical letter counts. It would
assert t_0+1>=16^N/11 for N consecutive AB/BA pairs. It is **false**:

    pairs = AB, AB, BA, BA;
    t states = 3514,5930,10007,16887,28497;
    (P_total,Q_total,C_total)=(531441,65536,95718);
    t_0+1=3515 <65536/11.

The native original is x=14055 and the native endpoint is 113987 after
sixteen live shortcut steps. No source reset occurs. For a genuinely
fixed pair word repeated N times, the old divisibility proof multiplies
the source by P-Q and uses a geometric carry sum. Changing the order
changes the carry sum, and that divisibility is unavailable. The example
refutes this direct extension only; it is not a counterexample to L9005
or to an unspecified replacement price.

The checker tested all 4094 nonempty pair codes of length at most
eleven. It checked their exact affine residues, native A/B admission,
the literal shortcut parity words, liveness, and 135168 exact floor
identities, with three terminal tails for every code. Its finite least
sources are diagnostic output only and are not evidence of an
asymptotic bound on an unchanged original.
