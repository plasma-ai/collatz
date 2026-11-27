---
name: theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_proof
title: "Cycle charge and the all-clock power exclusion"
desc: "Equal homogeneous coefficients force a terminal cycle charge; an elementary size inequality bounds its possible power exponents."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# Cycle charge and the all-clock power exclusion

***

Write O(x)=(3x+1)/2 and E(x)=x/2, applying each only with its actual
parity. For a positive integer x known to reach 1, let s(x) be its first
clock at 1, let o(x) count the odd steps before that clock, and put

    d(x)=s(x)-2o(x).

This definition is used only for explicitly terminating trajectories, or
conditionally when a proposed merger would imply termination.

## A necessary terminal charge

Suppose the two affine equalities in the claim hold. The homogeneous
equality and unique factorization give i=l and 6+a_i=F+b_i. Equality of
the constants then gives an actual meeting. Their equal affine data remain
equal when the same native letter is appended to both words.

The source word is

    OOOOEEOOOOEEEOEOEOEEEOEEOOOEEEEOEEE.

Its literal replay takes 719 to 1 in s=35 steps with o=16. Thus a
putative donor meeting implies that this donor also reaches 1. Extend the
meeting until both values equal 1 at a common clock L. Their first clocks
at 1 have the same parity, since their later values follow 1,2,1,2,... .
If the donor's first clock and odd count are t and b, coefficient equality
at L says

    6+16+(L-35)/2 = F+b+(L-t)/2.

Consequently the donor must satisfy

    2F-d(3^F-1)=9.                                      (1)

This is a necessary condition for an affine-zero merger at any earlier
clock as well. Adding different amounts of time before the comparison
does not avoid it: zero homogeneous defect already forced equal exit
clocks. The condition is not necessary for ordinary endpoint equality.

## All possible exponents lie below 27

For any positive x that first reaches 1 after a word with e even and b odd
steps, each even step has old/new ratio 2. Every odd step before reaching
1 has old value at least 3 and old/new ratio greater than 1/2. Multiplying
these inequalities gives

    2^(e-b) <= x.

Apply this to a donor satisfying (1). Since d=e-b=2F-9 and x=3^F-1,

    2^(2F-9) <= 3^F-1 < 3^F,
    (4/3)^F < 2^9.                                    (2)

But (4/3)^3=64/27>2. Hence F>=27 would contradict (2), so every possible
donor has 1<=F<=26. This bound is conditional only on a putative meeting;
it assumes no convergence theorem for untested exponents.

## The complete finite table

Literal replay of the 26 integers 3^F-1 gives the following charges. The
full words are retained in `evidence/assets/trajectories.json`; the
checker derives each row from its actual integer, also comparing the
retained word. Every entry reaches 1, and none has charge 9.

| Exponents F | 2F-d(3^F-1) |
| --- | --- |
| 1, 2 | 1 |
| 3, 4 | 2 |
| 5, 6 | 16 |
| 7, 8 | 6 |
| 9, 10 | 8 |
| 11, 12, 13, 14 | 23 |
| 15, 16 | 18 |
| 17, 18 | 33 |
| 19, 20 | 25 |
| 21, 22 | 45 |
| 23, 24 | 72 |
| 25, 26 | 67 |

This contradicts (1) and proves the all-clock, all-positive-exponent
exclusion.

## Ordinary merger and nonzero defect

Both 320 and 2 are positive, even and 3-free. The literal source prefix
319 -> 479 -> 719 has two odd steps. Append the displayed 35-letter
word, and compare with 1 -> 2 -> 1 from the cheaper donor. Therefore

    T^37(319)=T^2(1)=1.

At the source exit clock 35 the physical affine constant is
K=2^35-3^22. The power exit for F=1 is 2, and its one-letter E suffix has
constant J=-1. Their cross-multiplied homogeneous and constant defects are

    D_lead=2*3^22-3*2^35,
    D_const=2*(2^35-3^22)+2^35=-D_lead.

Each is nonzero, while their sum vanishes. This is an actual unequal-clock
defect cancellation that cannot be converted to an affine-zero power
merger by later cycle padding.

## Relation to the suffix language and controls

For H=x+1, the shifted odd letter is 3H/2 and the even letter is
(H+1)/2. The source numerator starts at -9, while a power exit starts
at zero. Thus membership with an admissible F>=1 in the formal language
S_(i+1)=3S_i union (S_i+2^i) would give exactly the excluded affine-zero
merger. The source's shifted numerator becomes positive at clock 21,
with M=883261 and odd count 11, but admissible membership never occurs.
Positivity of a single unchanged ordinary source therefore cannot supply
this hitting theorem in the stated generality.

The argument uses the explicitly replayed 1,2 cycle and its one odd step
per two clocks. For the controls 3x-1 and 5x+1, the complete cycles through
5,17 and through 13,17 respectively have their own letters and different
terminal data. No passage to 1 is assumed for those inputs. Their full
cycles are replayed by the evidence, and the shifted odd constant is -1
rather than zero in both controls. The theorem is an obstruction to one
3x+1 supplier, not a termination argument transferable to those maps.
