---
name: theory/models_computation/L9597_centered_expanding_grammars/_proof
title: "Proof of L9597"
desc: "Centered defects give closed-source cut bounds; exact affine prefix comparisons and following-run estimates prove both complete maximum descents."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Proof of L9597

For a temporal word u of length L and odd count k define

    S(u)=sum_j 3^(k-1-j)2^i_j,
    F_u(X)=(3^k X+sS(u))/2^L,
    e(u)=S(u)+3^k-2^L.

Thus F_u(s)-s=se(u)/2^L. Under concatenation, centered defects
combine with positive coefficients. A cyclic word assembled from
blocks of nonnegative defect, at least one positive, has positive
defect at every block cut. Its positive fixed point gives D>0 and

    X-s=s e(w)/D>0.                                      (1)

For H=10, F_H(X)=(3X+s)/4 and e(H)=0.

## Full-modulus integrality and native phases

A closed positive native source has the literal ordinary equation
sS(w)=DX. For matching source and target types, a centered cut map
Y=s+a(X-s) gives the full-word identity

    S(v)=aS(w)+(1-a)D.                                   (2)

In the first grammar a=4, so Y is an ordinary integer immediately.
In the second a=2/3. Multiplying (2) by 3 and s gives
3sS(v)=D(2X+s). Since gcd(D,3)=1, D divides sS(v); the fixed target
anchor Y=sS(v)/D is therefore an ordinary integer. This proves
divisibility by the complete D, not just its common factors with
another modulus.

For any literal word, each fixed phase has odd denominator dividing
D. Forward iteration from the integral fixed anchor gives that phase
a power-of-two denominator as well. Hence all phases are integral.
The rotated numerator is odd exactly when its first letter is 1,
because its first one contributes an odd term and all later terms
are even; at a leading 0 all terms are even. As s,D are odd, the
literal bits are therefore precisely the native parities. A positive
anchor and positive s make all forward phases positive.

For a=4 the numerator residue is multiplied by 4 modulo D. For a=2/3,
equation (2) multiplies it by 2/3 modulo D. Both factors are units,
since D is odd and coprime to 3. Thus gcd(S(v),D)=gcd(S(w),D): the
normalized fixed points have the same reduced odd denominator.

## The B,H grammar

The exact block data are

    F_B(X)=(19683X+22691s)/16384,
    F_C(X)=(19683X+100661s)/16384,
    e(B)=25990>0.

For K_s(X)=4X-3s, direct substitution gives F_C K_s=K_s F_B and
F_H K_s=K_s F_H. Composition proves (2), and (1) gives K_s(X)>s.

The source B phase after six steps is

    P(X)=(729X+665s)/64.                                 (3)

It coefficientwise dominates every source B prefix. Starting the
target C at K_s(X), subtract every one of its fifteen prefixes,
including both endpoints, from P(X). Every coefficient of X and s
in these differences is strictly positive. The exact check is finite:
start an affine phase at (alpha,beta), use

    (alpha,beta) -> (3alpha/2,(3beta+1)/2) at a 1,
    (alpha,beta) -> (alpha/2,beta/2) at a 0,

and start the target at (4,-3). The retained evidence reconstructs
all fifteen pairs; their minimum X coefficient is 243/64. This is
a coefficient certificate valid for every positive X,s.

After B, the source H anchors decrease toward s from F_B(X)>s.
The target H anchors decrease toward s from K_s(F_B(X)). The largest
target phase of any nonempty following H run is its first odd output,
6F_B(X)-4s. Its difference from the actual source phase (3) is

    P(X)-(6F_B(X)-4s)=(34263X+49815s)/8192>0.             (4)

Each cyclic H run has a preceding B. Equations (3)-(4) therefore pay
every target phase and every boundary, regardless of the number or
order of blocks or the lengths of following H runs.

With b>=1 B blocks and h H blocks, p=14b+2h and k=9b+h, so p<2k.

## The two-state grammar

Normalize s=1 in the following identities and write H_a(x)=1+a(x-1).
The three long words have data

    S(U)=11180018, S(V0)=9746719, S(V1)=15479915,
    ones(U)=14, ones(V0)=13, ones(V1)=15,
    e(U)=13865835, e(V0)=(2/3)e(U), e(V1)=2e(U).

Their lengths are 21. Comparing slope and centered defect gives

    F_V0 H_2 = H_(2/3) F_U,
    F_V1 H_(2/3) = H_2 F_U.                             (5)

Both centered states commute with H. For j in {0,1}, the source atom
A_j=UH^jU and target C_j=V1H^jV0 therefore satisfy
F_Cj R=R F_Aj, where R=H_(2/3). Restoring s gives R_s(X)=(2X+s)/3
and equation (2). All paired defects are positive, so (1) holds at
every cut. In particular 0<R_s(X)<X.

The source U map and its phase after sixteen steps are

    F_U(X)=(4782969X+11180018s)/2097152,
    P_U(X)=(1594323X+3682982s)/65536.

P_U coefficientwise dominates every U prefix. In A_j the phase
P_U(F_(H^j)(F_U(X))), at index 37+2j, dominates every source prefix.
Subtract all target prefixes starting from (2/3,1/3) from this actual
source phase. Literal branch composition gives the following strictly
positive lower bounds on their two coefficients:

| j | Prefixes, including endpoints | Minimum X coefficient | Minimum s coefficient |
| ---: | ---: | --- | --- |
| 0 | 43 | 3167547260859/137438953472 | 8220553206075/68719476736 |
| 1 | 45 | 5044591558449/549755813888 | 25641701739441/274877906944 |

The evidence reconstructs each coefficient and the source domination,
using the same affine recurrence as above. These finite rational
inequalities prove every internal cap for all positive X,s.

On a following free H run, corresponding anchors satisfy Y=R_s(X)<X
and both approach s from above. The odd branch is increasing, so its
target output is below the corresponding actual source output too.
This covers every free-run phase and all cyclic boundaries.

For b>=1 paired atoms, 2k-p=14b, independently of their j values and
the number of free H blocks. Thus the output again has p<2k. Both
A_0,A_1 have slope greater than 1; H has slope 3/4. The proof does
not impose an all-contracting source grammar.

## Nonterminality, scope, and controls

A display of the terminal unit cycle has p=2k. Since both outputs
have p<2k, each native unit output is nonterminal. To increase displayed
length, repeat v. Its numerator and divisor both gain 2^p+3^k and
every phase stays unchanged. No increase of least period is asserted.

The ordinary source equation is essential for native integrality.
Native offset examples in the research pages verify the construction
at their own offsets and are never divided to supply a unit source.
The terminal word, rational unit words 11100 and 1100, and the four
specified native 3x-1/5x+1 control cycles contain neither required
long block. The literal coefficients use multiplier 3, and positivity
uses s>0. No conclusion is asserted with the same constants for 5x+1
or with positive-offset inequalities at s=-1.

Finally every positive closed word in the second grammar must have
a free H, since the paired atoms expand. At a cut after that H,
R_s F_H=G_1, where G_1(X)=(X+s)/2. Thus the output can also be
viewed as a direct G_1 trial at the preceding cut. The two-state
factorization proves its complete cap; it is not a distinct source
of integrality beyond the full centered family.
