---
name: theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_proof
title: Proof of guarded quarter absorption
desc: Exact affine identities preserve one original quarter source through finite returns; a positive rational price table proves uniform separation from elementary payments.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of guarded quarter absorption

***

This is the author-recorded proof of
[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|the guarded quarter-return statement]].
All words and prices have the card's conventions. The original is the
positive integer R=2^i w, U=3^i w, i>=3, gcd(w,6)=1.

## Native affine words

A word A of length t with p odd letters has a formal affine map

    A(x)=(3^p x+C_A)/2^t.

Its unique native input residue modulo 2^t can be constructed one
parity bit at a time. Alternatively, an integral final value from an
integer input forces every intermediate parity to be native: the first
wrong branch produces a reduced denominator 2, and every subsequent
E or O doubles that denominator. It can never return to an integer. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Positive native inputs remain positive. Thus endpoint integrality is
sufficient here, with positivity checked at the start.

## Seed and returns

The seed words have affine data

    P(x)=(9x+38)/64, Pq(x)=(27x+58)/64.

For U=11 mod 64 put m=(3U+31)/64. Then

    P(U-1)=3m-1, Pq(U/9-1)=m.

Since i>=3, U/9 is a positive odd multiple of three. The canonical
head of its path is Q-1 for Q=2^(i-2)w=R/4; its complete initial
odd run has length i-2 and reaches U/9-1.

Let a=4782969=3^14, N=4194304=2^22, with
B0=6867833, B1=6886265. Direct word composition gives

    D_e(x)=(a x+B_e)/N,
    H_e(x)=(a x+3B_e+a-N)/N.

The exact driver residues are r0=2469887 and r1=4007935 modulo
N. On these residues f_e(m)=(a m+B_e)/N is integral, and

    H_e(3m-1)=3f_e(m)-1.

Both words are native by the preceding denominator argument. The
identities and all guards are exact; an arbitrary formal switch between
the two letters is not being admitted.

## Absorbing exit and finite-code induction

The exit words satisfy

    F(x)=(81x+1891)/2048,
    G(x)=(243x+1810)/2048.

Consequently

    F(3m-1)=G(m)=(243m+1810)/2048.                 (1)

The exact integral residue is m=1754 mod 2048, and both words are
native on it. Inducting through an actual finite return code preserves
the pair (3m_j-1,m_j), with the **same two trajectories** throughout.
Appending (1) proves

    P H_e1 ... H_et F (U-1)
      = Pq D_e1 ... D_et G (U/9-1).              (2)

The unchanged source price is Q=R/4<R. The induction never treats
an intermediate rank as a new original or chooses another CRT lift at
a checkpoint.

Every finite concatenation in (2) has one native binary cylinder for U.
Its endpoint identity makes the incoming word integral on that cylinder,
so no extra incompatible parity condition occurs. At a fixed i>=3,
invert the odd number 3^i modulo its binary modulus to obtain the
unit residue w. Infinitely many positive odd representatives avoid
divisibility by three. This proves finite-family realizability for
each code, not occurrence along every positive original.

For the empty code the length is 17 and the guard is U=81099 mod 2^17.
For code0 the words are

```text
W = EOEEEOEEOOOOOOOOOOEEEOOOEOEEOEEOEEEEOEO
V = EOEOOEOOOOOOOOOOOOEOEEEEEEEOEOEEOEOOOEE
```

They have length 39, with 20 and 22 odds, and

    W(x)=(3486784401x+632193604054)/2^39,
    V(x)=(31381059609x+660087879262)/2^39.

Subtracting their leading coefficients from the physical carries gives
the common shifted offset 628706819653. Thus

    W(U-1)=V(U/9-1)=(3^20 U+628706819653)/2^39.

The original guard is U=134986246795 mod 2^39; the corresponding
incoming guard is U/9=76082451187 mod 2^39. Appending O to W
strengthens it to U=684742060683 mod 2^40, fixing the merger
endpoint to be odd.

## Exact elementary-price table

For a prefix A of W, length t and odd count p, put
D=C_A-3^p, so its state is y=(3^p U+D)/2^t. On the strengthened
guard let b=v2(y), determined by the following E letters before the
next O. Set F_A=D+2^(t+b)>0 and v=v3(F_A). Whenever i+p>v,

    rho(y)=alpha U+beta,
    alpha=2^v 3^p/(3^v 2^(t+b)),
    beta=2^v F_A/(3^v 2^(t+b)).                  (3)

For a direct odd-only price use b=0 and F_A=D+2^t; retain the
row only when kappa(y+1) is even. The initial direct row has F_A=0
and is exactly R. All other retained offsets are positive. Formula
(3) is exact, since the summands in 3^p U+F_A have unequal ternary
valuation when i+p>v.

The 40 forward rows and 32 noninitial valid direct rows are generated
by the displayed finite words and (3). Exact rational comparison gives

    max(v-p)=0, beta>0, min(alpha)=3^17/2^35.

The minimum occurs for forward normalization at clocks 32 through 36;
its intercept is 28375769375/2^35. The evidence recomputes every row
from the words and checks the minimum without rounding. For every i>=14,

    alpha U/R >= (3^17/2^35)(3/2)^14
              =3^31/2^49
              =617673396283947/562949953421312 > 1.

All valuations in (3) are fixed because i+p>v. Hence every forward
price through 39 exceeds R, and every valid noninitial direct price
does too; the initial direct price is R. Nevertheless (2) pays R/4
at clock 39. This proves the claimed unbounded-reserve separation.

For any fixed finite code, append O to its original word and construct
the same finite table. Initially D=-1; E preserves D and an O at
zero-based position h sends D to 3D+2^h. The first letter is E,
so every O has h>=1 and induction gives D>=-1. Every noninitial
direct offset D+2^t is therefore positive. The initial forward offset
is also positive because the first letter E forces b>=1. Thus all
forward offsets and all noninitial direct offsets are positive. Choose
i larger than every v-p and large enough that every positive rational
coefficient alpha satisfies alpha*(3/2)^i>=1. This is a finite
computable threshold for that fixed code. No uniform threshold over
all codes is asserted.

## Fixed original and limits

Take i=14,w=50912252195. Then R=834146339962880,
U=243511723968866955 and Q=208536584990720. The two first-even
paths first meet at clocks(39,39), at 1544454572640941; their head
clocks are(53,51). Exact trace comparison also rules out an earlier
unequal-clock meeting of this particular pair. Through clock 39 the
minimum rho is915232339342780>R and the minimum valid direct price
is R. The first smaller rho is observed at 40 and physically merges
after normalization at 42. This is a genuine earlier source payment,
not a renamed forward normalization.

The proof supplies no assertion that an arbitrary original follows a
finite permitted code and then this exit. Other exits and infinite
nonabsorbing behavior remain open. Nor does it repair every frozen
quarter pair: a terminal phase obstruction may require unequal clocks
or another source.

## Natural opposite-sign control

For O_-(x)=(3x-1)/2, use endpoints U+1 and U/9+1 and put
m=(3U-31)/64. The same seed words yield (3m+1,m). The returns
preserve that pair with m'=(a m-B_e)/N on opposite residues, and
the same exit words satisfy

    F_-(3m+1)=G_-(m)=(243m-1810)/2048,
    m=294 mod 2048=-1754 mod 2048.

The corresponding full original guard is U=-134986246795 mod 2^39.
Positive ordinary fixtures verify this mirror. Therefore the finite
merger grammar is not a sign-based proof of universal convergence.
The missing occurrence or well-founded progress input must distinguish
the known control cycles. With 5x+1 the displayed affine constants
change and do not give the same quarter identity.
