---
name: theory/models_computation/L9595_native_affine_block_descent/_proof
title: "Proof of L9595"
desc: "A common prefix congruence makes the affine anchor maps native; closed-source bounds and finite affine phase comparisons pay the complete maximum."
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:40:00Z
---

# Proof of L9595

For offset s the branches are z/2 and (3z+s)/2. The common prefix
U=110111011101 has length 12, odd count 9, multiplier A=19683, and
numerator C=32591. Its block with e trailing zeros is

    F_e(X)=(A X+C s)/2^(12+e).

Each literal source anchor satisfies

    X=1115s (mod 4096), hence X=27s (mod 64).             (1)

Indeed A*1115+C is divisible by 4096, and A is odd. The source
prefix and its integral endpoint supply this congruence. It does not
require the endpoint immediately after U to be odd; that stronger
condition would incorrectly exclude positive tail lengths.

## Intertwining and the full native divisor

For H_s(X)=(aX+bs)/d, a target of the same block type, with numerator
B_e, satisfies H_s F_e=G_e H_s exactly when

    d B_e=aC+(2^(12+e)-A)b.                            (2)

For (a,b,d)=(59,39,32), the three words in the statement have
numerators 41093,56069,76037. These equal

    B_e=36101+39*2^(7+e), e=0,2,3,

and satisfy (2). Equation (1) makes Y=(59X+39s)/32 an odd positive
integer: (59*27+39)/32=51 and s is odd. Compose (2) around the
whole source. With Q=2^p, A_total=3^k and D=Q-A_total this gives

    32S_v=59S_w+39D,
    sS_v=D(59X_0+39s)/32=D Y_0.                       (3)

This pays the entire output divisor. In particular at s=1, D divides
S_v using the source's ordinary congruence and D divides S_w. No
coprimality with an auxiliary odd denominator is invoked.

Here is an elementary check of every intermediate parity. All fixed
phases of a literal word have odd denominators dividing D. Starting
from the integral fixed point Y_0, branch composition gives each phase
a power-of-two denominator as well. Hence all are integers. At an
odd phase its rotated numerator and s,D are odd, so the phase is odd.
At a zero phase the rotated numerator is even, so that phase is even.
Thus the full word is its native itinerary. Since s>0 and Y_0>0,
all phases are positive.

## Complete maxima in the main family

The source block peak occurs after ten steps, with value

    C_source(X)=(6561X+10181s)/1024.                   (4)

Directly composing the twelve prefixes of U shows that (4) dominates
their slopes and constant coefficients. Tail zeros decrease the value.
Consequently M_source=C_source(N), where N=max_j X_j.

For e=0 the target is (1011)^3. Its endpoint dominates all its
prefixes coefficient by coefficient, and equals H_s(X_(j+1)). It
is at most H_s(N). For e=2 or 3 the target phase after five steps is

    C_target(X)=(4779X+6455s)/1024.                    (5)

Its slope dominates all other target phase slopes. For e=3 its
constant coefficient also dominates. For e=2 the only additional
comparison is with the phase after ten steps, and (5) dominates that
phase exactly when X/s>=3013/2655. These are finite exact affine
comparisons, reproduced by composing every prefix in the evidence.

The closed source supplies the needed lower bound. Let x be its
smallest block anchor. The preceding anchor is at least x, and its
block length is at most 15. Its recurrence implies

    32768x >= 19683x+32591s,
    x/s >= 32591/13085 > 3013/2655.                   (6)

Thus (5) bounds every e=2 or 3 block. An e=0 source block strictly
increases its anchor, so a largest anchor cannot begin such a block.
At a largest anchor (5) is attained. Finally C_target(N)>H_s(N),
which includes all e=0 target blocks. Therefore

    M_target=(4779N+6455s)/1024,
    M_source-M_target=(891N+1863s)/512>0.             (7)

This includes all even phases and cyclic boundaries. It is not only
a bound on the retained odd anchors, which can increase under H_s.

## Exact domain of the first fixed map

Given a numerator S, length L and odd count k, its first bit is forced
by S modulo 2. For an even S remove a zero and replace S by S/2.
For an odd S remove a one and replace S by (S-3^(k-1))/2, reducing
k by one. A negative remainder or an extra one is impossible. This
decodes a word uniquely when it finishes with remainder and odd count
both zero.

Apply this to B_e=36101+39*2^(7+e). Tails 0,2,3 give the stated
words. Tail 1 forces a negative remainder; tails 4,5,6,7 force a
tenth odd bit. For every e>=8, the first fifteen forced bits are
101110101011001, which already use nine ones and have numerator
36101+2^15. The remaining quantity is

    39*2^(e-8)-1>0.

It cannot be represented using zero remaining ones. At e=8 it forces
a zero then a tenth one; for e>=9 it immediately forces a tenth one.
This proves the exact all-tail cutoff, not just a finite search.

## Two other slopes repair two missing tail pairs

At unit offset every ordinary source anchor is X>=1115 by (1).
For tails {1,3}, take (a,b,d)=(4345,-1155,2048). The numerators of
1001110111011 and 101110011011100 are 75625 and 61765. For tails
{2,4}, take (a,b,d)=(3769,2109,2048). The numerators of
10111010101110 and 1010110011101010 are 56581 and 107197.
Each satisfies (2). Each affine map takes the entire congruence class
X=1115 mod 4096 to positive integers. Composing (2) proves

    d S_v=aS_w+bD,

so the same full-divisor argument gives a native closed target.

To check every target phase, write its affine value after substitution
as alpha X+beta. Subtract it from (4) at s=1. For all prefixes of
each of the four listed target words, the coefficient of X is strictly
positive and the difference at X=1115 is strictly positive. The finite
list is produced exactly by starting from (1,0), applying
(alpha,beta)->(3alpha/2,(3beta+1)/2) at a one and dividing both
coefficients by two at a zero. The retained evidence checks every
coefficient and endpoint, with rational arithmetic. These inequalities
prove the cap for all X>=1115, rather than for sampled inputs.
Every target phase is therefore below the corresponding source block
peak, and hence below the whole source maximum. The same positivity
calculation includes the map with negative constant term.

The two maps cannot be freely switched within one source: equation
(2) assumes one map at all anchors. Coverage of arbitrary mixtures is
not a conclusion.

## Nonterminality, displayed length, and the open consumer

The three languages have k=9m and p<=16m<2k. Their native unit
outputs therefore cannot be the terminal cycle or a repeated display
of it, since every terminal display has p=2k. If a longer displayed
word is required, use v^2. Its full numerator and denominator are
(Q+A_total)S_v and (Q+A_total)D. It has the same actual phases and
maximum. Its least period is not claimed to increase.

A least-maximum hypothetical nonterminal unit source in any of these
languages consequently gives a contradiction. No source-coverage
theorem is proved. The offset examples in the linked research pages
test native arithmetic at their own offsets, without division to
manufacture a unit source. Positive s and the multiplier 3 are used
explicitly; this argument does not assert the same languages or caps
for 3x-1 or 5x+1.
