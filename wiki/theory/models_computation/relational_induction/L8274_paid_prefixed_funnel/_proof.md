---
name: theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_proof
desc: "Exact incoming-word arithmetic, an original-price inequality and two native half-ladder compositions."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_proof

***

All starts, parameters and induction substitutions below are ordinary
integers. For a word F write T_F(z)=(A_F*z+C_F)/D_F, where
A_F=3^(number of O) and D_F=2^(length). The recurrences for an
appended letter are C_(FO)=3*C_F+D_F and C_(FE)=C_F.

## The fixed incoming word

Define Q by the following literal length-99 word:

    OOEOOEOOEOOEOOEOOOOOEOOEOOOEEEOEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOEEOE

It has 64 odd letters and C_Q=19436404165243288413578634703109.
For H=(OOE)^11 Q the recurrence gives

    |H|=132, #O(H)=86,
    C_H=558245026568800274973983582068981977260413.

The source word S in the statement has length 1065 and 676 odd
letters. Write its carry as C_S. The following are exact finite
integer comparisons, checked from these two literal words:

    2^128*(C_S*2^(-1065)-10)-C_H = 0 modulo 3^86,
    alpha=3^590/2^937, 1/4<alpha<1/3,
    beta=(C_S-10*2^1065-C_H*2^937)/(3^86*2^937),
    -1<beta<0.

The modular inverse of 2 is taken modulo 3^86. Since
x=(3^676*n+C_S)/2^1065, its residue modulo 3^86 is fixed by
the source word. The first congruence therefore proves integrality of

    m=(2^128*(x-10)-C_H)/3^86=alpha*n+beta.

Here n>=9. The two strict bounds imply 0<m<n. As x+6 is
divisible by 16, v=(x-10)/16 is an integer, and the affine identity
gives T_H(m)=v. An integer start and an integer endpoint of a
shortcut word force every intervening letter to be native: at a first
wrong parity the value has an odd numerator over a positive power of two,
which later multiplications by 3 and divisions by 2 cannot remove.
Positivity of m then makes v and every intermediate state positive.

## The unbounded native macros

Write x=2^e*w-6, e>=4 and w positive odd. Direct computation gives

    x --EOEE--> 3*2^(e-4)*w-1,
    v=2^(e-4)*w-1.

Each of the next e-4 odd letters is native, by
T(2^a*z-1)=3*2^(a-1)*z-1 for a>=1. Their endpoints are

    X=3^(e-3)*w-1=3Y+2,
    Y=3^(e-4)*w-1.

The zero-length macro when e=4 is included. Y is a positive even
integer because it is reached from the positive m. If Y=2 modulo 4,
X is divisible by 4 and

    T_EE(X)=X/4=T_EO(Y).

If Y=0 modulo 4, put u=Y/4. Both paths instead have the native
continuations

    T_EO(X)=9u+2, T_EE(Y)=u.

The latter identity supplies a reachable mixed pair and no merger.
It does not license an induction call on u without its original price.

## The full exponent progression

[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272]]
supplies, for every exponent in its full progression, a positive
multiple of 9 native on S with x=2^e-6. Its e is odd and greater
than 4. Thus w=1 and Y=3^(e-4)-1 is 2 modulo 4. The direct
composition applies to every exponent, without a binary refinement.

The source witness word has length 1065+4+(e-4)+2=e+1067.
The helper witness word has length 132+(e-4)+2=e+130. These
are displayed certificate clocks, not claims of first meeting.
Under strong induction at n, the proved 0<m<n gives convergence
of m and hence n. This is local coverage, not closure of all originals.

## Controls

The +1 carries enter both the fixed congruence and the identity
X=3Y+2. Even the terminal calibration x=26 fails the word EOEE
for both altered maps 3x-1 and 5x+1: after EO their values are
19 and 33, respectively, so the next E is not native. The true
top-bit pairs (5,1) and (17,1) remain in disjoint cycles under those
controls. No finiteness-only transfer of a head certificate is used.
