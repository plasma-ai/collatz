---
name: theory/models_computation/L9603_small_flank_rotation_defect/_refutation
title: "Refutation of L9603"
desc: "A fixed integer certificate exhausts every common-flank rotation pair of a high-minimum positive word."
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Refutation of L9603

Take the temporal word

    01110111101110110111110111110110001100110011111100011001101101000.

Its type is (65,41), hence it is primitive, and

    D=420491770248316829,
    S_0=137924565802269063254,
    min_i S_i=68962282901134531627,
    max_i S_i=18312018059943927052600.

The source recurrence reconstructs every S_i with integer arithmetic.
Each normalized phase exceeds 164 and is less than 43550. In particular
all phases exceed 3 and the positive-word hypotheses hold.

For every unordered pair of rotations, remove the longest common
prefix and then the longest disjoint common suffix. Their lengths
and suffix odd count determine the exact factor 2^a3^b. There are
65*64/2=2080 pairs. The minimum divided absolute difference is

    685339331315819791 > 420491770248316829 = D.

It occurs at zero-based cuts 14 and 20. Their common prefix is
11011111011, of length 11, and the disjoint common suffix is empty.
The retained checker independently constructs both rotated words,
the complete integer phase list and every pair, verifies exact
division by the flank factor, and compares the resulting integer
minimum. This exhaustive finite calculation is the computational
part of the refutation.

The same witness refutes the less permissive prefix-only small-defect
assertion: removing an additional suffix can only decrease the
absolute defect. It also defeats any restriction to pairs obtained
by exchanging adjacent middle blocks after a common prefix.

Finally gcd(D,S_0)=1. At native offset D every phase is an ordinary
integer, but normalization gives a nonunit rational cycle. No
ordinary unit counterexample to the cycle conjecture is supplied.

## Scope of a translation repair

At the displayed cut and native offset D, all translated starting
labels S_0+bD strictly between zero and the original maximum have

    -328<=b<=43221.

The evidence follows every one of these 43550 labels for exactly
65 shortcut steps, rejecting any phase outside the strict cap. None
returns to its start with exactly 41 odd steps. This completely
excludes only scale-one, one-cut, one-source-period translated
partners. Other cuts, scales, types and windings are outside that
finite exclusion. It is not a universal barrier to affine selection.
