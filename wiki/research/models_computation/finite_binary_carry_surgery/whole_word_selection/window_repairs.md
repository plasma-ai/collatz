---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs
title: "Full-modulus insertion and replacement certificates"
desc: "Exact offset-235 range, an offset-13 long-window descent, and valuation selection with every integrality and height cost retained."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Full-modulus insertion and replacement certificates

***

## Complete insertion range

At positive odd offset s write S=sB=DX, where X>s is the integer
minimum. Put f_r=4^r-3^r and g_r=gcd(D,D_r)=gcd(D,f_r).
The exact insertion condition is

    D_r divides D(X-s), or equivalently N_r=D_r/g_r divides X-s.

The complete candidate set satisfies D_r<=D(X-s); once it fails,
D_(r+1)=4D_r+3^r A excludes every later r. This is a finite range,
not an existence argument. The simplification is of this full numerator
and does not constrain other edits to transmit through g_r alone.

For s=235, source (893,1457,2303,3572,1786) has
w=11100, p=5,k=3,Q=32,A=27,D=5, B=19 and S=4465=5*893.

| r | D_r | g_r | N_r | divides X-s=658 |
| --- | ---: | ---: | ---: | --- |
| 1 | 47 | 1 | 47 | yes, quotient 14 |
| 2 | 269 | 1 | 269 | no |
| 3 | 1319 | 1 | 1319 | no |

At r=4, D_r=6005>3290=5*658; this excludes the entire tail.
N_4=1201<N_3, so a cutoff based on monotonicity of N_r would be wrong.
The selected whole word is 1110010 and its phases are

    445,785,1295,2060,1030,515,890.

Its maximum is 2060<3572. For every positive odd u, scaling the offset
to 235u and every label by u preserves native parities and the same
certificate. The all-r condition is N_r dividing 658u, with cutoff
D_r<=3290u. In particular r=1 always works and r=2 works exactly
when 269 divides u. Dividing by 235 gives the rational unit source
19/5 and output 89/47; it does not give an ordinary integer transfer.

At s=1 the source integrality still licenses the exact divisor criterion,
but [[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_index|L9584]]
gives N_r>Q>X-1 for every r. The calibration therefore supplies no
unit selector.

## A window that escapes the complete-source obstruction

Use [[theory/models_computation/L9585_whole_window_quotient_certificate/_index|L9585]]
with the offset-13 source through 131. Its primitive type is (24,15)
and complete maximum 2786. A rotation factors as

    U R = 00011110011111 | 1011011010,
    u=1048, v=1445, L=14, kappa=9, h=10, j=6,
    A_R=729, Q_R=1024.

Choose V=1101101011011010110110. Then VR=(11011010)^4,
of displayed type (32,20). Direct composition gives

    D_source=2428309, B_source=195759064,
    13 B_source=D_source*1048,
    B_V=18464221,
    D'=808182895, B_output=19831564885,
    13 B_output=D'*319,
    r=3^14*1048+13*18464221-2^22*1445=-D'.

Thus t=-1, y=1048-729=319 and z=1445-1024=421. The primitive
output is

    319,485,734,367,557,842,421,638.

Its maximum is 842<2786 and its native word is 11011010, of type
(8,5). Every output phase is checked, including the retained factor
from 421 to 319. The source itself meets M<2^24. Changing its
interior, rather than retaining its whole word, is the relevant repair.

Replacing U by the same-type word 11011010110110 also gives this
primitive cycle, displayed three times. The longer V displays it four
times. Displayed length therefore supplies no extra primitive divisor.
For odd positive scaling zeta, the residual is -zeta D' and all labels
and caps scale by zeta. Division by 13 instead gives t=-1/13.

## Exhaustive finite windows

For each fixed window and changed type, solve the full congruence on B_V
from L9585, enumerate actual half-words, join their complementary residues,
and test all phases. For same-type windows the first tested length is
L=max(1,p-H), H=floor(log2(M-1)), followed by L+1.

| Offset and minimum | p | H | L | changed integral / lower presentations |
| --- | ---: | ---: | --- | --- |
| 235, 893 | 5 | 11 | 1,2 | 0/0; 2/2 |
| 13, 131 | 24 | 11 | 13,14 | 0/0; 1/1 |
| 71, 3985 | 27 | 15 | 12,13 | 0/0; 0/0 |
| 149, 667 | 42 | 13 | 29,30 | 0/0; 0/0 |
| 991, 6481 | 42 | 15 | 27,28 | 0/0; 1/0 |
| 2617, 10339 | 15 | 15 | 1,2 | 0/0; 0/0 |

At offset 13, L=18 gives 37 changed presentations, including 6 of the
source and 31 lower presentations. For type increment (2,1), the
offset-235 L=1 test gives 15 lower presentations, including 1101100
with maximum 1700; none of the other stated minimal windows succeeds.
At offset 13, increment (8,5) gives no candidate at L=13 and the
displayed certificate at L=14. These are specified finite classes,
not a census claim for all possible replacements.

Integrality alone can increase the maximum. At offset 991 the source
rotation and an integral replacement are respectively

    110010101110111000111100111011001111010110,
    000011111011011011011100101111001111010110.

The new start is 43024 and maximum 99854, exceeding the source's 53756.

## Source-dependent quotient and valuation selection

For fixed R and changed type, first enumerate the exact endpoint quotient
interval in L9585; reject t=0. At y=u+A_R t,z=v+Q_R t set
C=(2^ell z-3^b y)/s. If C is integral, the valuation decoder decides
its unique word, then every phase is checked. No target cycle is supplied
to this procedure.

On the offset-13 source, h=11 gives four nonzero endpoint quotients for
each of increments (0,0),(2,1),(8,5): respectively all four fail the
decoder, all four fail integrality of C, and all four fail the decoder.
At h=10 there are 23 quotients. For (0,0) and (8,5), 22 fail decoding
and one gives the cycle through 319. For (2,1), all 23 fail integrality.

The decoder is checked against all 2046 words of lengths 1 through 10.
The endpoint semantics are checked in 13570 exact cases with
s in {1,3,13,235}, y in {1,...,60}, length 1 through 7, and both
actual and perturbed endpoints. Its semantic theorem is the actual
orbit condition, not a supplier. At unit offset C is automatically an
integer, but word legality and complete height remain separate open
requirements.

## All-r controls

For the rational unit words 11100 and 1100, D_1 is respectively 47
and 37, exceeding |B-D|=14 and 2. The positive increasing D_r
therefore cannot divide B-D at any r>=1. Unit terminal X=1 instead
gives zero numerator and only terminal outputs.

For native controls let H be the terminal word fixing 1, with slope
a_H/q_H, and D_r=q_H^r Q-a_H^r A. The four examples are:

| Map | source minimum | H | abs(D_1) | abs(D(X-1)) |
| --- | ---: | --- | ---: | ---: |
| 3x-1 | 5 | 1 | 11 | 4 |
| 3x-1 | 17 | 1 | 2465 | 2224 |
| 5x+1 | 13 | 11000 | 971 | 36 |
| 5x+1 | 17 | 11000 | 971 | 48 |

In the first two, A>Q and a_H=3>2=q_H, so
|D_r|=a_H^r A-q_H^r Q is strictly increasing. In the last two,
Q>A and q_H=32>25=a_H, so D_r is strictly increasing.
Each D_r is prime to the multiplier, making integrality equivalent to
divisibility of D(X-1). The first-r comparisons exclude every r,
not just the first eight explicit rational outputs checked by the program.
