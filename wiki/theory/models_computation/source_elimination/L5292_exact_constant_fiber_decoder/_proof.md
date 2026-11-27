---
name: theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder/_proof
title: "Proof of the exact constant-fiber decoder"
desc: "The final integrality congruence forces every native branch and identifies the sole candidate for each odd count."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of the exact constant-fiber decoder

## The binary guard of a word

For a word W of length L with h letters O, composition gives

\[
W(a)=\frac{3^h a+B(W)}{2^L}.
\]

The integer input a follows all prescribed native branches if and only if
the numerator is divisible by 2^L. The forward implication is immediate.
For the converse, reduce the numerator modulo two. If the first letter is O,
the constant is even, so a is even and the first branch is native. If the
first letter is E, its constant contribution is multiplied by an odd power
of three, while all later contributions are even. Thus B(W) is odd, a is
odd, and the first branch is native. After making this integral first step,
the remaining length-(L−1) word has integral final output. Induction proves
the converse and every intermediate binary guard.

Since 3^h is invertible modulo 2^L, the guard is exactly one residue class:

\[
a\equiv r_h:=-B(W)3^{-h}\pmod {2^L}.
\]

Two starting integers in this class have the same first L native letters.
At each step their difference is multiplied by one or three and divided
by two; before the Lth step the remaining difference is even. The parity
sequence is therefore determined by the residue. The argument concerns
integrality and guards, not positivity of an arbitrary representative.

## Uniqueness and the algorithm

Fix L,B,h. A word with these data must be the native length-L word from
r_h. Compute that one word and check its actual odd count and affine
constant. If they are h,B, it is a solution; otherwise there is no solution.
This proves both uniqueness and completeness. For L=0 the sole empty word
has h=0 and B=0; arithmetic modulo one gives the same conclusion.

For all h, compute M=2^L and the inverse u=3^(-1) modulo M once. Start with
r_0=−B modulo M and update r_(h+1)=u r_h modulo M. For each h, a walk of
L steps and the constant update cost O(L) integer arithmetic operations.
There are L+1 values of h. Computing the one inverse also fits within the
O(L²) total, with L=0 handled separately. The size of the integers and the
bit cost of arithmetic are not bounded by this statement.

Residues zero and one are permitted formal inputs to this decoding
calculation. They are not asserted to represent a positive physical source
n=a−1. A source certificate must separately establish its positive native
input, every guard, and its claimed canonical rank.

## Exact retained fiber

For L=28 and B=422849469, the retained certificate consists of the following
four words. The decoder checks every h from zero through 28, accepting
exactly these four.

| h | Word |
| ---: | --- |
| 9 | `EEEEEOEOOOEEEEOEEEOOEOEEEEEO` |
| 10 | `EOEEEOEOOOEEEEOEEEOOEOEEEEEO` |
| 11 | `EEEOOEOEEEOOEEEOEOEEOOEEOOEE` |
| 12 | `EOEOOEOEEEOOEEEOEOEEOOEEOOEE` |

The finite checker additionally compares the decoder with complete word
enumeration at lengths one through eight, covering 262 exact constant
fibers. This calibrates the implementation; the preceding proof supplies
the result for arbitrary L and B.

## Controls and scope

The guard argument uses an odd branch multiplier and works with the native
shifted branches of the 3x−1 and 5x+1 controls too. This is appropriate: it
decodes words and makes no convergence assertion. On 5x+1, a positive source
must also lie on the native shifted lattice a=3n+1. The shared evidence
replays full positive native control cycles and preserves that lattice.

The proof is author-recorded. Finite calculations and the universal guard
argument have not received independent whole-statement verification.
