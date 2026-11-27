---
name: theory/g2_divergence/L4855_paid_shadow_phase_entry/_proof
title: Paying the phase from the actual ternary past
desc: The source prefix fixes five and only five available ternary factors, and two explicit identities give a literal positive continuation.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Paying the phase from the actual ternary past

***

This proves [[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|L4855]]
at author standing. Use the words A,B,V,X,Y on that card. Put

    G(x)=(17x-131155)/7776 = (17x+1037)/(32*3^5)-17,
    P(x)=(17x-15)/32.

The negative rational z=-295171/19683 reaches -61 after A. The input
word B fixes -61, while the output word V fixes -17. Both words have
length 11 and seven ones. The map G sends -61 to -17. Their equal
linear coefficients and this one exact value therefore give

    T_V G = G T_B.

Direct affine composition of the 92-letter words gives the second identity

    T_Y G = P T_X.

The retained evidence reconstructs both from the digits, so no search or
return policy is a premise. The return was obtained by first using fourteen
output ones to reach the state (17x-148339)/32, then a controlled carry
return of the type in L4604. This explains the construction, but the exact
92-letter equality alone proves the fixed exit used here.

## All twenty input steps are paid

Write x=T^20(n). Since A has fourteen ones and sends z to -61, its
actual affine identity is

    17x+1037
      =3^5(17*19683*n+17*295171)/2^20.

The parenthesized integer is a ternary unit: 19683=3^9 and
17*295171 is not divisible by three. Thus v3(17x+1037)=5 for every
ordinary n following A. These five divisions are supplied by the actual
past; no deeper ternary residue of n is assumed. Consequently

    G(T^20(n))
      =(17*19683*n+17*295171)/2^25-17
      =(334611n-565407437)/33554432.

Every possible continuation, whether it starts with B or directly with X,
begins with 11000. Hence the first 25 input bits are those of z and

    n=31435423 modulo 33554432.

The displayed output m is integral and equals 313463 at the smallest
positive representative. Its slope is positive and less than 1/100,
and its offset is negative. Thus 0<m<n on the entire source class.
Using the unnormalized slope 17/32 instead would have original leading
coefficient 17*3^14/2^25>1. The ternary payment is therefore essential to
this acquisition, not a cosmetic change of its endpoint formula.

## Literal loops and return

At the input endpoint of any number of B copies, the preceding prefix
has 14+7r ones and maps z to -61. The same source identity gives

    v3(17x+1037)=5+7r.

Thus G(x) has no ternary denominator there. The next input starts with
11000, the first five bits of -61, so x+61 is divisible by 32 and G(x)
is an ordinary integer. At the end of X the next input path starts at P;
L4853's guard gives its positive integral P endpoint.

For each B/V loop and the X/Y return, the starting and ending values
therefore are integers. The identity
3^q y_start+C(output)=2^L y_end forces the starting output into the unique
binary residue for the indicated output word. Starting with the positive
ordinary m, induction makes every output word literal and every subsequent
value positive. This avoids assuming that a formally chosen output bit is
available on the already fixed source.

After X, the two tails are related by P and the supplied actual P-path.
L4853 gives divergence and H2 equivalence for those tails. The prefixes
A B^r X and V^r Y are finite for this n, so the same properties hold for
the original n and m. The strict original inequality gives the least-source
contradiction asserted by the card.

## Controls and scope

For the unchanged B/V loop, the constant residual T_V G-G T_B is
-18230545/7962624 for 3x-1 and -4885899965/7962624 for 5x+1.
Thus the literal phase repair uses the ternary positive-additive identities.
It makes no convergence claim for the cousins.

The input must have the specified actual entry and actual return X. A
controlled word found from a carry is not a forced future of n. This
proof neither installs X on another input nor shows that a hypothetical
divergent H2 source lies in this language. It completes one source-paid
repair while leaving general phase selection and actual-return coverage
open. No independent review is claimed.
