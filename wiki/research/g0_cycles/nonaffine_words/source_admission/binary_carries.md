---
name: research/g0_cycles/nonaffine_words/source_admission/binary_carries
desc: "Boolean and cyclic binary-carry folds have decorated inverses but do not force ordinary target admission."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_admission/binary_carries

***

The source is a primitive exponent word with original counts K=rt,A=rR,
r>=2. Write its binary parity word, split into r tapes of length R,
and retain the chosen phase. These constructions address the word part
of the [[research/g0_cycles/nonaffine_words/source_admission/_index|whole-source sketch]];
positivity, conductor cancellation and nontriviality are separate guards.

## Boolean folding

Columnwise XOR emits one R-bit word. Retaining r-1 source tapes gives
the exact inverse for the missing tape. The output ones determine its
positive exponent word f. The entire literal target is computed from
its fixed-point equation and must satisfy q(f)|d, not merely a local
congruence. AND and OR are comparison rules; they need additional lost
bit data for an inverse.

If an ordinary source has A<2K, a nonzero emitted binary word has at
most R=A/r<K ones. Any admitted nontrivial target therefore has smaller
actual odd period. This conditional rank bound does not assert that the
output is admitted or nontrivial.

For all 768 plus-linked cuts in the retained 164-source bank, AND gives
768 positive nonintegral outputs and OR gives 768 negative outputs.
XOR gives 750 positive nonintegral, 12 positive integral and six negative
outputs. On the original conductor-2428309 word (1^12,2,3,7), the
three-tape XOR target is (4,2,2), with conductor 229 and native anchor
293825389/229. The retained pair-terminal word gives (1,1,6), also of
conductor 229, with anchor 46137871/229.

On the source word
(1,2,1,2,1,2,2,1,1,2,2,2,1,1,3), the same XOR rule gives
(1,2,1,2,2), conductor 13 and integer native anchor 59586967. Here the
entire target determinant 2^8-3^5=13 already divides the source forcing.
This is an actual changed-period native construction, not uniform
ordinary admission.

## Cyclic binary carries

Let s_i be the sum of the r source bits in column i. For scale h=1
(sum) or h=r (average), solve

    h b_i+2c_(i+1)=s_i+c_i,       c_R=c_0,
    b_i in {0,1}, c_i integers.

If B=sum_i 2^i s_i, U=sum_i 2^i b_i and M=2^R-1, summation gives
hU=B-Mc_0 with 0<=U<=M. Conversely this equation determines the bits
and every carry, with an exact closing seam. Since 0<=B<=rM and
0<=hU<=hM, all possible initial carries lie in [-h,r]; h is either
1 or r. Thus the implemented finite enumeration is complete.

Retain r-1 tapes and the carry row. The missing source bit is
h b_i+2c_(i+1)-c_i minus the retained column sum. This supplies a
decorated inverse, not an inverse from the emitted word alone.

For two tapes, multiplying by 2 modulo 2^R-1 rotates a binary word.
Thus the sum and average constructions have cyclically rotated outputs;
they are not independent repairs. Each gives 678 positive nonintegral,
62 negative and 28 positive integral outputs over the same 768 cuts.
Every one of the 28 integral outputs is non-distinguished, lowers the
original period and has the full target determinant D_h dividing d.
This finite observation is not a necessity theorem.

One success has d=6487, source

    (1,1,1,1,1,1,1,1,2,2,1,3,2,1,2,1,2,2,4,2),

cut 5, target (1,2,1,2,1,1,1,4,1,2), conductor 6487 and anchor
140365. Literal edges and the carry seam are replayed.

For the original prime control, the three-tape sum at cut 0 gives
(5,1,2), conductor 229 and anchor 410384221/229. On the large-exponent
source word it gives (2,1,5), conductor 229 and anchor 70420961/229.
Every original odd-phase rotation remains nonintegral. Averaging gives
no output: gcd(3,255)=3 does not divide the column integer B, which is
352 at the original cut. At forcing 191 every tested two-tape rotation
gives a negative output. Correct binary carries have not supplied the
missing target conductor cancellation.

## Mean half-carry decoding

For a plus-linked half source, suppose the number
C_f=(C(u)+C(v))/2 is actually the carry of a positive word f with
counts (t,R). Equation (1) in the source sketch then gives native target
anchor (x+y)/2. If it is integral, its odd numerator and odd determinant
force an odd anchor, and its entire literal word is admitted. The period
is smaller. On the ordinary domain R/t<2 excludes the fixed point.
The condition is exact carry-set membership, not merely integrality of
the average of two carries.

No mean decodes on the 768 retained cuts. Of the mean carries, 428 are
even and 340 odd. A separate complete test covers the 143 cells
2<=t<=10, t<R<=26, 2^R>3^t and binomial(R-1,t-1)<=300000.
It enumerates 2845265 half words and all 11781 unordered distinct
plus-linked half-carry pairs; none has its mean in the same carry set.
This is finite nonmembership, not an all-size progression-free theorem.
The existing
[[research/g0_cycles/nonaffine_words/source_seams/_index|mean-seam analysis]]
likewise distinguishes exact mean membership from a rounded target.

The domain check on the required 3x-1, 5x+1 and negative unit controls
finds coprime original (K,A), so no proper equal-clock block folding is
available. Repeating these sources to create a block divisor is forbidden
as a rank argument. A separate exact search of unit-forcing equal-half
controls enumerates only the 246 cells specified by its code: t=3,...,8,
R<=48, at most 400000 half words per cell, and the two odd multipliers
adjacent to the exact root 2^(R/t). No primitive full unit cycle is found
among 8328025 half words. It says nothing outside that finite domain.

The [[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|evidence entry point]]
reconstructs every stated word, fixed point and literal row, with full
conductor checks. No symbolic success is reported as ordinary coverage.
