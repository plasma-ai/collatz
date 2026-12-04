---
name: theory/models_computation/source_elimination/L10031_early_full_carry_payment/_proof
desc: "A cheaper full-carry entrance at original clock four, with the full normalization and excursion retained."
tags: []
sources: []
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10031_early_full_carry_payment/_proof

***

## Standing, family and exact word

This proof is author-recorded. Use the native 3x+1 shortcut map and the
family in [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]].
It supplies positive canonical originals, n=27 mod48, the formula for R,
and T^(N+36)(n)=3^A-10 with A+23 odd letters. The first four letters
are OOEO, so

    H=T^4(n)+1=(27R+12)/16.

In the shifted coordinate W=x+1 the inverse E and O operations are
E: W->2W-1 and O: W->2W/3, the latter only when 3 divides W.
Starting at H, use this inverse word, with 0=E and 1=O:

    001000010001110001111100111011101110111111111011110111

Its length is 54, with 35 O letters and 19 E letters. Successive rational
affine substitution gives the endpoint

    W=(2^50*R-1058673301032856)/3^32
     =(2^86*2^N-503098316049809038952223112)/3^55.       (2)

The shared evidence redoes every substitution with exact fractions.

## The exact integral guard

Write N=N0+DN*j, N0=181549864782 and DN=188286357654=2*3^23.
For distinct nonnegative j,jprime, elementary lifting at 3 gives

    v3(2^N_j-2^N_jprime)=24+v3(j-jprime).              (3)

Indeed the exponent difference is 2*3^23*(j-jprime), and
v3(4^m-1)=1+v3(m). At J=79740531530516 modular powering in (2)
gives numerator valuation exactly 55. Therefore (3) makes (2) integral
for j=J mod3^31. Conversely, two integral numerators differ by a
multiple of 3^55, so (3) forces j=J mod3^31. This characterizes the
entire integral guard, not just a list of samples.

The fixed j*=326211293769454532 has j*=J mod3^32. Its numerator
valuation is exactly 55, hence r=0. In contrast J+2*3^31 has r=1.
The evidence retains these residues and exact higher-normalization
lifts; it does not omit their extra canonical letters.

## Every intermediate letter is native

The starting H is integral. If an inverse O were the first illegal
letter, the resulting reduced denominator would be divisible by 3.
An E preserves this negative 3-adic valuation, and an O decreases it
further. No later letter can restore final integrality, contradicting
(2). Thus every O is legal on the whole stated guard.

Every inverse state is at least 2: E sends W>=2 to 2W-1>=3; a legal
O has W>=3 and gives 2W/3>=2. Inverse E produces odd W, representing
an even source value x=W-1; inverse O produces even W, representing
an odd x. Reversing the word is therefore a native forward trajectory.
The endpoint is even because the last inverse letter is O.

Since 2^50<3^32 and C>0, W<R. Let r=v3(W) and Q=W*(2/3)^r.
This is a positive even integer prime to 3, and Q<=W<R. Its first r
forward letters are O and carry Q-1 to W-1: at the i-th step the
shifted value is 2^(r-i)*W/3^(r-i), still even, for i<r.
Following the reversed 54-letter word proves

    T^(54+r)(Q-1)=T^4(n).

This retains the same original R and both complete head clocks.

## Excursion and terminal interpretation

Exact affine comparison of the 55 inverse states gives the maximum

    (8192R-1919)/9 < (8192/9)*R.

For each other state's aR+b, the maximum has at least as large a
coefficient and dominates at R=28, hence at every R>=28. These are
exact rational comparisons, included in the retained evidence.

The extra inverse normalization letters only decrease W, so they do
not enlarge this maximum. The prefix EE O reaches 9R/2; four following
E letters reach 72R-15. The choice leaves two available O letters
unused, illustrating why compulsory full-run normalization loses heads.
All comparisons are signed rational inequalities at the unchanged R;
temporary values exceeding R do not invalidate the final cheaper price.

Continue the meeting along the source to its terminal. Source clock
N+36 corresponds to donor clock N+86+r. The common suffix has A+20
odd letters, since the source first four contain three. The donor has
35+r+(A+20)=A+55+r odd letters at this terminal identity germ.

For j*, the price has leading ratio 2^50/3^32<1 and r=0. Thus its
later terminal-relative compact states and merger at clock 121 do
not exhibit whole-bank nonpayment before that merger. The pairwise
identities remain valid; an earlier donor already meets at source 4.
The actual j* has residues 20 mod27 and 128 mod243, outside the
previous three-E and four-E paid classes.

## Controls and remaining gap

This proof uses positivity and divisibility of one fixed integral
original at every step; separate finite lifts are not an infinite orbit.
For 3x-1 the first four native bits of n=27 mod48 are 1000, and for
5x+1 they are 1001, whereas here they are 1101. In general the useful
shifted coordinate for ax+c is W=(a-2)x+c, with inverse E:2W-c and
inverse O:2W/a. The present word and original cut do not transport
unchanged to either control. Their positive cycles remain intact.

This is a paid congruence class, not a selector for every positive
original. In particular, neither increasing the finite bank nor dropping
the temporary excursion proves a universal payment bound.
