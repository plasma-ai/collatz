---
name: theory/g2_divergence/L4854_joint_paid_phase_obstruction/_proof
title: A common negative shadow for four paid outputs
desc: An explicit rational prefix and cycle give joint pole bursts, and modular power-of-two completions make the inputs ordinary and convergent.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# A common negative shadow for four paid outputs

***

This is the author-recorded proof of
[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|L4854]].
All rational parity statements use an odd denominator and the numerator's
parity. Negative rationals are used only to obtain finite cylinders; the
constructed sources and their four outputs are ordinary positive integers.

## One exact shadow

Let

    z=-295171/19683,
    A=11111011100011111100,
    B=11000111101.

Direct branch composition gives T_A(z)=-61 and T_B(-61)=-61.
The B cycle has length 11 and seven ones, hence multiplier 2187/2048>1.
The four affine original-source formulas take z to the following values.
Their literal finite words end at -1:

| source | value at z | word ending at -1 | length l |
| --- | --- | --- | --- |
| P | -166036/19683 | 001011111110010 | 15 |
| Q | -96140/6561 | 00100111110110 | 14 |
| R | -128945/6561 | 11110111001100010000 | 20 |
| C | -161750/19683 | 011101101110010100 | 18 |

These are short exact rational computations, reconstructed by the evidence.
The future after each output word is all ones, since T(-1)=-1.

## Ordinary inputs with a complete future

For r>=1 put W=A B^r 11000 and M=|W|=25+11r. Its last five bits are
the first five bits of B, so W is a prefix of the literal tape of z.
Let s be its weight and C_W its affine carry:

    T_W(x)=(3^s x+C_W)/2^M.

The last one makes C_W a ternary unit. The element 2 generates the units
modulo 3^(s+1). For completeness, 4=1+3 and binomial expansion inductively
give v3(4^(3^j)-1)=j+1; the order of 2 is therefore 2*3^s, the number
of units. Choose an arbitrarily large q>=1 with

    2^(M+q)=C_W modulo 3^(s+1),
    2^(M+q)>C_W+31*3^s.

Then n=(2^(M+q)-C_W)/3^s is an ordinary integer greater than 31 and
divisible by three. The defining equality forces its literal prefix W:
modulo 2^M, 3^s is invertible and W has exactly one source residue.
Its terminal value is 2^q. The rest is q zeros followed by the 1,2 cycle.
This proves convergence, not just a finite compatibility assertion.

The first six input bits are 111110, so n=31 modulo 64. All four stated
original formulas are therefore integers. At n=31 they equal 16,22,17,4,
respectively; their slopes are positive and less than one and their offsets
are negative. They are consequently positive and strictly smaller than n.

## Full input envelope and absence of an early descent

In A the odd runs start at positions 0,6,12 and have lengths 5,3,6. Their
scores from the original cut are respectively 15,-3,-6. Every later run
in B^r11000 has length at most four. Since it starts at position at least
20, its score is below 15. During an odd run the score falls by five per
step. The final zero tail and the 1,2 cycle also give no larger score.
Thus the complete future satisfies D_n(0)=15, and the original cut is
present-dominated of depth five.

All homogeneous prefix multipliers of A are at least one. At its end the
multiplier is 3^14/2^20. The smallest relative prefix multiplier within B,
including its final guard 11000, is 9/32. Their product is

    3^16/2^25 = 43046721/33554432 > 1.

Each whole B multiplies by 2187/2048>1. Hence every input homogeneous
prefix multiplier through W is at least one. The positive additive carry
then gives T^t(n)>=n for every t<=M. The large output bursts all occur
within that interval.

## Joint output bursts

The ordinary n and rational z have the same first M parity bits, so
v2(n-z)>=M. The four original affine slopes have 2-adic valuations
-h_i, with h_P=5 and h_Q=h_R=h_C=6. Their outputs therefore agree
with the corresponding rational outputs for at least M-h_i parity bits.
After the respective l_i-letter words in the table, the ordinary output
has an odd run of length at least M-h_i-l_i. This number is nonnegative
for every r>=1. Thus

    D_(m_i)(0) >= 3(M-h_i-l_i)-2l_i
                =3M-3h_i-5l_i
                >=3M-118 =33r-43.

The agreement assertion uses the elementary parity-cylinder isometry:
on either common branch a difference is multiplied by an odd unit and
divided by two. This proves the claimed first-bit agreement by induction.
No future input or output bits are selected after fixing n.

The condition n=0 modulo 3 also gives v3((17n+49)/64)=0. Therefore the
valuation-normalized candidate

    ((17n+49)/64)/3^v3((17n+49)/64) - 5

is exactly m_C on these inputs. Stripping further available ternary factors
does not escape this particular counterfamily.

## Scope, controls and verification

The construction refutes the stated fixed-menu same-cut bound, even with
ordinary integrality, original payment, a full input envelope and no earlier
descent through the observed bursts. It does not show that any output lacks
cofinal shallow exits, nor that an output fails H2. Increasing r changes
the ordinary input; no infinite integer is obtained by a limiting argument.

The negative cycle, pole words and affine formulas are exact for 3x+1.
They are not asserted for the signed or quinary cousins. More generally,
an obstruction to a local depth selector would not be a convergence theorem
for either cousin. L4853 separately tests its unchanged cycle repair on
both maps and obtains nonzero residuals.

The finite checker verifies the rational identities, six ordinary finite
joint replays, and three symbolic convergent completions. Their binary
expansions are unnecessary: exact modular equations and the affine identity
certify positivity, ordinary integrality, the terminal power of two and
the full input envelope. No independent examination is claimed.
