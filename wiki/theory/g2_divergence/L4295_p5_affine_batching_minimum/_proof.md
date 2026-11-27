---
name: theory/g2_divergence/L4295_p5_affine_batching_minimum/_proof
title: "Minimum slope for uniform dyadic affine P5 batching \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# Minimum slope for uniform dyadic affine P5 batching — proof

Put v=(x+5)/36. The formal depth-two and depth-three maps are
8v'=9v and 16v'=27v-1. A uniform recoding means that for every
word of k input blocks there exists one output parity word with the same
total length and odd count for which the affine endpoint identity holds
identically in v. The output word can depend on the input word.

Consider a uniform map y=a v+b, with fixed dyadic rational a,b and
0<a<17, on the entire P5 grammar in the v coordinate. Allow an arbitrary
fixed number k of input blocks at a time and any literal output word with
that batch's total length and odd count. These conditions are necessary
for an affine map with nonzero slope between the indicated return clocks.

The all-depth-two word fixes v=0. Its output fixes y=b under 3k shortcut
steps containing 2k odd steps. Thus b is a rational with odd denominator;
dyadicity makes b an integer. Positivity of the word deposit makes b=-B<0.
The corresponding positive signed 3x-1 cycle has odd fraction 2/3. If all
its odd values were at least 7, its multiplier identity would give

    8^k=product_(odd steps)(3-1/u) >= (20/7)^(2k)>8^k,

a contradiction. Its minimum odd value is 1,3 or 5. Direct iteration of
these three values leaves only the cycle 5,7,10 with this odd fraction.
Hence B belongs to {5,7,10}, for EVERY batch size k.

The all-depth-three word fixes v=1/11. Its output fixes
y=a/11-B under 4k steps containing 3k odd steps. Since the fixed-word
denominator 27^k-16^k is odd, a is both dyadic and of odd denominator,
hence an integer. Therefore a is one of 1,...,16.

For each of the 48 candidates B in {5,7,10}, a in {1,...,16}, represent
y=-(11B-a)/11 and iterate its numerator by

    u -> u/2 if even,      u -> (3u-11)/2 if odd.

Every candidate has a nonzero preperiod; none is periodic at all. The
longest complete path to a repeated value has 26 steps. The exact paths
are in the shared evidence output and are regenerated from all 48 specified inputs
by evidence/util/profile_descent.py. No cached trajectory is required.
Thus no candidate can be fixed by the all-three batch, for any k.

This proves optimality of slope 17 in this precise constant dyadic affine
batching class. It does not restrict state-dependent offsets, changing
relative clocks, odd-denominator maps on additional residue classes,
nonlinear maps, or operations on a single actual orbit.

The slope 17 is attained with b=-5 and k=1 by the exact dictionary
8y'=9y+5 (110), 16y'=27y+38 (0111). This establishes the
minimum, not only the exclusion of smaller slopes.
