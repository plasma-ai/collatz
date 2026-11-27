---
name: research/models_computation/recursive_source_guards/_defect_recursion
desc: "An exact inverse-clock defect state, a one-EOE exit and a conditional compiler for positive-carry packet companions."
tags: []
sources: []
created: 2026-10-26T23:05:00Z
updated: 2026-10-26T23:05:00Z
---

# research/models_computation/recursive_source_guards/_defect_recursion

***

The target of this recursion is a paying literal merger for one unchanged
positive original. The uniform comparison in
[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|L5484]]
settles one part of its complement: while every E follows at least two
consecutive O letters, no smaller ancestor can spend only the original
odd allowance q+v3(n), regardless of inverse clock. It does not prove
that a positive original ever leaves this grammar.

The exact comparison state at matching inverse odd counts is

    X=2^h Z+c,
    h'=h+a-g,       c'=(2^a c+2^h'-1)/3,

where g and a are the reference and competing inverse gaps. The plus-three
guard is literal, x=2 mod3 at an odd inverse. In the separated-even
grammar, g is 1 or 2 and no two 2's are consecutive. Allowing a single
pair of consecutive 2's corresponds to one EOE in the original forward
word and can create a state which the barrier excludes.

## A propagating critical carry

Suppose at a cut after a common odd count the state is

    h=H>=1,            c=5*2^H-1.

One reference gap pair (g_1,g_2)=(2,1), with competing gaps (1,1), sends
it exactly to

    h=H-1,             c=5*2^(H-1)-1.

Both intermediate carry formulas are integral. After H such pairs the
state is h=0,c=4. One more reference gap 2 with competing gap 1 gives
h=-1,c=5/2. A final reference odd inverse then identifies the competing
original as (3n+11)/4. These identities describe the comparison; the
following compiler verifies the actual integer guards.

Let H>=1 and K>=1 be integers, and put

    n=2^(3H+3)K-5,        Z=3^(2H+2)K-5,
    X=2^H(Z+5)-1,        m=(3n+11)/4.

The literal word (OOE)^(H+1) sends n to Z, and the literal word
O^(2H+1) sends m to X. Their integrality and parity follow directly
from the displayed powers of two and three. All values are positive.
Thus any actual head merger T^a(Z)=T^b(X) completes an unequal-time
merger of n and m. If the head words have the same odd count and b-a=H,
the full clocks differ by two and their odd counts by one, giving

    delta=3/4,          beta=11/4.

Since n>=59, m<n. If additionally 3|n, then rho(pi(n))=n+1 and

    rho(pi(oddpart(m))) <= (2/3)(m+1)
                         = (n+5)/2 < (2/3)(n+1).

The extra condition is necessary for this stated comparison with the
original canonical rank. The packet and companion tails cost O(log n);
no bound or existence theorem for the head merger is asserted.

This is a conditional compiler, not a proof of seeds for every H or K.
It replaces a long tail by the state (H,5*2^H-1) only after an actual
head supplies that state. The original source label, its weight, its
rank threshold and the whole head guard remain part of the certificate.

## Exact first test with one EOE

The retained seed in
[the evidence asset](evidence/assets/critical_seed.json) has H=6,
n0=208098580718682107 and m0=156073935539011583. Its complete words are

    w=OOEOOEOOEOOEOOEOOEOOEOOEOEOOEOOEOOEOOEOOEOOEOOEOOOEOOEOOEOO,
    u=OOOOOOOOOOOOOOOOOOOOOOOEOOOOEOEOEEOEOEOOOOOEEOEOEEOEEEEEE.

They have lengths 59,57 and odd counts 40,39. The first word has no EE,
exactly one EOE, and every prefix has multiplier greater than one.
Removing the initial (OOE)^7 and O^13 gives an actual head with clocks
38,44 and 26 odd letters on each side. At the head's starting values,
X=64(Z+5)-1; the common endpoint is 4388838124317985034.

The complete binary guard is n=n0+2^59*z for z>=0, with companion
(3n+11)/4. A binary lift changes both meeting values by 3^40*z.
At z=0, the canonical ranks are 92488258097192048 and
104049290359341056, so this base representative is not a rank-paying
reassignment. At z=2, the fixed original is

    n=1361020085325529083,   m=1020765063994146815,
    rho(pi(n))=1361020085325529084,
    rho(pi(m))=680510042662764544.

Here 3|n and the rank pays. The actual original has no forward canonical
rank decrease through clock 59; the companion is not credited merely
because the original has already descended. The checker replays this
same integer and its full words. It does not infer the conclusion from
a varying-source limit or transfer the rank payment from z=2 to z=0.

## What the compiler does not close

The seed relation is a narrow exact equation. No argument shows that a
fixed unresolved original must encounter it, or an alternative paying
relation, at a finite later head. The first test supplies one complete
binary family and a reusable conditional tail, not an original-source
tail estimate.

A simple proposed closure also fails: a fixed pair of inverse blocks
cannot preserve the family c=A*2^h-1 while strictly increasing h, if it
returns the constant -1 to itself and uses the same number of odd steps
on both sides. Formally an odd inverse fixes -1. An even inverse sends
it below -1, and both inverse operations thereafter keep it below -1.
Consequently a return to -1 uses only odd inverse letters. Its competing
clock then equals its odd count, while the reference clock is at least
that count, so the clock difference cannot increase. This rules out that
specific fixed-block seed loop; it does not rule out changing the carry
constant or a different head.

The next open construction is a source-aware recursion through such
changing carry states, retaining the original threshold and exact guards.
The signed boundary of each accepted merger is still
a(delta_n-delta_m) with its original positive a. Neither a successful
seed nor a change of guard transfers mass to the absorber by itself.
The complete native control cycles remain nonabsorbing as checked in
the linked L5484 evidence; the sign and modulus of their inverse guards
do not satisfy the plus-three comparison identities.
