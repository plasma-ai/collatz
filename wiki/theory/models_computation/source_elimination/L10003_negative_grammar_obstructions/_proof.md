---
name: theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_proof
desc: "The exact negative companion grammar excludes two rational zero tails for every offset and clock, even after the source floor clears."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_proof

***

## Negative constants and the finite cutoff

Induct on t. If a new negative constant is 3(-2^r)+2^t with r<=t,
then it is negative only for r=t or r=t-1. These give -2^(t+1)
and -2^(t-1), respectively. Old constants persist, and -2^t is
realized by O^t; this proves the negative classification. A newly
created constant is 2^t modulo 3, so no element is divisible by 3.

For any positive odd C, all O positions in any word producing C have
index at most floor(log2(C+3)). Indeed positivity persists and each
subsequent O creates at least 2^s. At the first positive transition,
oddness of C forces the negative predecessor to be -1; hence that
transition creates 2^s-3<=C. (If the first positive value were even,
all subsequent values would remain even.) E letters leave the constant
unchanged. Thus membership of a positive odd C in the union of all G_t
is decided by G_(floor(log2(C+3))+1).

For C=109, a negative predecessor would require 2^s=112, impossible.
A positive predecessor at the last O can only occur for s=0,2,4,6,
and would have to be 36,35,31,15, respectively. The first two are
absent at clocks 0 and 2, max G_4=11 excludes 31, and divisibility
by 3 excludes 15. Therefore 109 is absent at every clock.

## Two native zero tails

At Y=745/81 the source x0=Y-10=-65/81 has word OOOO followed by
E forever: its first four O letters give x4=0. The formal source
constants are -10,-29,-85,-251,-745, followed by -745 forever.
None is a negative power of 2. For t>=4,

    S_t=(2^t-16)/81,

so the first clock at or above 9 is 10. At every clock the source
constant is outside G_t; it therefore cannot equal any companion
constant, independently of offset or of the companion's native word.

At Y=-109/2187 the word OOOOEEEEOOEEEEO gives x15=0 and constant
c15=109. Earlier constants, after the first letter, are odd and
negative and never -1. The initial constant -10 is not a negative
power of 2 either. Thus all earlier constants are outside G_t by the
negative classification, and all subsequent constants are outside by
the result for 109. Exact recurrence gives first floor crossing 13.
The evidence checks both rational native words and the finite arithmetic
used in these assertions.

Every companion starts with formal constant -1 and evolves by the
operations defining G_t. Its actual native word is a subset of the
formal possibilities, so exclusion from G_t suffices for every integer
offset d. This is an all-clock conclusion for these two rational
sources, not a classification of all rational obstructions.

## What positivity changes

For a positive integer x0=3^A-10, finite floor crossing does imply a
later positive constant: w_t=1+c_t/2^t is then positive; while c_t<0,
an O multiplies w by 3/2 and an E increases it. Infinitely many O
letters would force w>1, whereas finitely many would leave a positive
integer on an impossible infinite halving tail. The quantitative
version is in [[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004]]. Neither argument
supplies a native merger after the constant becomes positive.
