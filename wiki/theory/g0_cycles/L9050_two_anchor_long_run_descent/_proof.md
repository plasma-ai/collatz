---
name: theory/g0_cycles/L9050_two_anchor_long_run_descent/_proof
desc: "Exact core conjugacies, full numerator transport and primitive descent for independent long runs."
tags: []
sources: []
created: 2026-10-28T08:26:05Z
updated: 2026-10-28T08:26:05Z
---

# theory/g0_cycles/L9050_two_anchor_long_run_descent/_proof

***

Write f_e(x)=(3x+1)/2^e. Words are applied from left to right, so
T_(UV)=T_V composed with T_U. For a word of length K and sum A,
T_U(x)=(3^K x+N(U))/2^A, with the literal recurrence
N_(Ue)=3N_U+2^A. Put Delta(U)=2^A-3^K.

Let V and W be the words in the statement. Their exact data are

| word | K | A | N | letters above one |
| --- | --- | --- | --- | --- |
| V | 16 | 28 | 300425335 | 8 |
| W | 12 | 14 | 680713 | 2 |

Set

    a(x)=(614269/16384)(x+1)-1,
    b(x)=1+(614269/531441)(x-1).

Thus a fixes -1 and commutes with f_1, while b fixes 1 and commutes
with f_2. Substitution of the table gives two affine identities:

    T_W composed with b = a,
    T_V composed with a = b composed with f_2^14 composed with f_1^14.

These are equalities of both rational affine coefficients, not equalities
at one cycle point. Equivalently,

    T_W composed with f_2^(-14) composed with T_V = f_1^14.

Both cores are positive words and V is nonbinary. This is a closed
nonbinary two-anchor chain with smooth coefficient denominators.

For r,n>=14 let X_(r,n)=1^(r-14) V 2^(n-14) W. Commuting a through
the initial ones and b through the middle twos gives

    T_(X_(r,n)) composed with a
      = T_W composed with f_2^(n-14) composed with T_V
          composed with a composed with f_1^(r-14)
      = a composed with f_2^n composed with f_1^r.

Each X has length r+n and sum r+2n. It has
8+(n-14)+2=n-4 letters above one, whereas its source has n.
Concatenation telescopes the common map a around any number of blocks,
with no restriction on their order or independent run lengths. Since the
source and target have the same counts, comparison of the affine constant
coefficients gives

    16384 N(t)=614269 N(w)+597885 Delta.

## Full divisor and ordinary closure

Delta is odd and prime to three. Write g=gcd(N(w),Delta),
N(w)=g u and Delta=g v, with gcd(u,v)=1. The identity and the fact
that 16384 is a unit modulo Delta imply

    gcd(N(t),Delta)=g gcd(614269 u+597885 v,v)
                  =g gcd(614269,v).

In particular, Delta divides N(w) implies Delta divides N(t). This uses
one complete source and its closing divisor, not independent congruences.
For a rotation past a first letter e the numerator satisfies

    2^e N(next rotation)=3N(current rotation)+Delta.

Consequently the full gcd is rotation invariant. If N(t)/Delta is an
integer, every target rotation is integral because Delta is odd. Every
rotation numerator is odd; the values are positive when Delta>0. The
successor equation then has exactly the prescribed valuation e, since
the next value is odd. Thus the target is an actual positive ordinary
cycle. Its boundary values are a(x), which are positive for positive x.

## Original primitive rank

Construct on the primitive source word. Write E=A-K>0 and let b_s be its
number of letters above one. The target has the same E and strictly
fewer such letters. If the target is primitive, the second coordinate
of (E,b_s) falls. If its primitive root repeats s>1 times, the root's
excess is E/s<E, so the first coordinate falls, irrespective of its
source language. This is the original primitive rank comparison.

The source contains ones, hence A<2K. Its target also has A<2K and so
cannot be a repetition of the trivial word (2). Repeated source
presentations are handled by constructing on their primitive root and
repeating the target. Under m-fold repetition the common factor
(2^(mA)-3^(mK))/(2^A-3^K) multiplies both numerators and the conductor,
so the full gcd formula also remains exact at the original presentation.

## Controls and scope

The constants and core identities use multiplier three. Direct substitution
with multiplier five fails. The native 5x+1 cycles through 13 and 17 have
nonbinary exponent words (1,1,5) and (1,3,3), outside this binary source
language. The native 3x-1 cycle through five has word (1,2), whose runs
are short, and the cycle through seventeen is nonbinary. Their negatives
in 3x+1 remain controls; no sign-independent cycle exclusion is inferred.
Positive one, including the repeated presentation (2,2), has no one-run
and lies at A=2K. The strict ordinary consequence uses positive unit
forcing, complete ordinary closure, and the least primitive rank.

No arbitrary binary or nonbinary source coverage follows from this
substitution. All statements here retain author standing.
