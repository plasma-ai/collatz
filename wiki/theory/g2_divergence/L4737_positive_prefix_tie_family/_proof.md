---
name: theory/g2_divergence/L4737_positive_prefix_tie_family/_proof
title: Literal words, prefix prices and fixed-source restriction
desc: A paired affine relation survives a repeated block and is annihilated by two fixed suffixes; binary source cylinders make every finite word ordinary.
tags: []
sources: []
created: 2026-10-29T03:15:00Z
updated: 2026-12-09T08:21:53Z
---

# Literal words, prefix prices and fixed-source restriction

***

**Verification.** Author-recorded argument and exact literal checks; no
independent review. The parameterized statement follows from the algebra
below, not from a finite range of tested parameters.

For a parity word w, write its affine numerator as 3^k n+C(w) and its
denominator as 2^L. Appending a bit p replaces C by 3^p C+p2^L,
k by k+p and L by L+1. Induction on the bits gives exactly one
source class modulo 2^L. Equivalently its residue is
-C(w)3^(-k) modulo 2^L. Indeed, either lift of a length-L source
class preserves its first L bits, and the two lifts change the next
state's parity by the odd number 3^k, so exactly one lift has each
specified next bit. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Positive representatives have literal positive
histories.

## The paired relation

The fixed prefixes of W_r and V_r have length fifteen and affine maps

    n -> (3^13 n+1648339)/2^15,
    m -> (3^10 m+141901)/2^15.

For m=n-4 their outputs X,Y satisfy

    X=27Y+128, or X+7=27(Y+5).

The middle blocks act as

    101: X -> (9X+7)/8,
    110: Y -> (9Y+5)/8.

They multiply both X+7 and Y+5 by 9/8 and preserve the relation.
The suffix maps are

    X -> (3^8 X+18085)/2^17,
    Y -> (3^11 Y+857893)/2^17.

Their outputs agree since 3^8*128+18085=857893. Hence the two
complete affine maps, at n and n-4 respectively, are identical for
every r>=0. Their counts are k_r=21+2r and L_r=32+3r, so

    C(V_r)-C(W_r)=4*3^k_r.

An explicit coefficient check is

    18085-7*3^8 = 857893-5*3^11 = -27842,
    3^11*(141901+5*2^15)-3^8*(1648339+7*2^15)=4*3^21.

The first identity cancels the coefficient of 8^r; the second is the
coefficient of 9^r. The deposit relation and the binary cylinder formula
show that n realizes W_r if and only if n-4 realizes V_r. The first
eight bits of W_r are one and the ninth is zero, so n=255 modulo 512.
Every positive representative is therefore greater than four.

## Prefix prices and a witness

For r=1, exact evaluation of the two finite words gives minimum
nonempty prefix prices 3/2 and 2187/2048 respectively. At the entry
to the repeated middle block, the prices are 3^13/2^15 and 3^10/2^15.
Within a block the relative prefix prices are

    W: 3/2, 3/4, 9/8;    V: 3/2, 9/4, 9/8.

They are safe at these entry prices. Each further block raises the
entry price and every following suffix price by 9/8. Thus all
nonempty prefix prices exceed one for every r>=1. The r=0 pair
does not have this property: V_0 has price 3^17/2^27<1 at time 27.

For r=1 the deposits are 103578579787 and 480151295095. The W_1
source class is 31849086719 modulo 34359738368. The positive lift

    n=66208825087, m=66208825083

has common odd endpoint 181407355127 at time 35 and common multiplier
3^23/2^35. The evidence computes every actual valuation v_2(3x+1)
and reconstructs the displayed words; no rational inverse is used.
If a different lift ends at an even common state, the identity at
that state still holds, and any further common halvings multiply
both complete prices equally.

## Strict payment and the fixed-source restriction

If n is divisible by three, z=(2n-9)/3 is a positive odd integer and
T(z)=n-4. Prepending this one odd step to V_r gives a complete gain
(3/2)Q_r against the original's Q_r. This pays the entire W_r prefix.

After the fifteen-bit prefix on n-4,

    Y+5=(59049n+69545)/2^15.

Each repeated 110 block consumes three powers of two from Y+5.
The suffix on Y begins 10; at its entry Y_r is 1 modulo 4, so
v_2(Y_r+5)=1. Consequently

    v_2(59049n+69545)=16+3r.

The numerator is positive for positive n. Its finite valuation fixes
r, proving that the unbounded family prices do not give arbitrarily
many blocks at one unchanged ordinary source.

Immediate repetition also fails for this particular family. Its original
has v_2(n+1)=8, while n-4 has v_2(n-3)=2. In the divisible-by-three
subclass, z+1=2(n-3)/3 has valuation 3. Neither output starts with
W_r's run of eight odd steps. Other words are not ruled out.

## Controls and scope

Under 3x-1 the deposits change sign and the same two formal words have
source difference -4 instead of +4. The positive cycles through 1,5,17
remain valid; their zero potential does not meet the positive divergent
potential hypothesis of the descent application.

Under native 5x+1 the prices are 5^k/2^L. The difference of the two
suffix deposits is 10 modulo 25. All prefix and middle contributions
are divisible by 25, while the power of two multiplying the suffix is
a unit modulo five. The full deposit difference has 5-adic valuation
exactly one for every r. Since k_r>=23, dividing it by 5^k_r does
not produce an integer source difference. The ternary translation is
therefore not a quinary ordinary-source construction.

At a later anchor x=T^t(n0) of full previous price P_t, the local tie
has relative gain 1/P_t against n0; the extra ternary predecessor has
relative gain 3/(2P_t). More common blocks do not change those ratios.
The identity proves a supplier on its exact source classes. No theorem
puts every hypothetical minimum into those classes.
