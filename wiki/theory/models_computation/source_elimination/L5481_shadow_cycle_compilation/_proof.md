---
name: theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_proof
desc: "A dyadic cut isolates the remaining odd allowance; two negative cycles then give explicit integer companions."
tags: []
sources: []
created: 2026-10-26T20:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_proof

***

This is the author-recorded proof of
[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_index|L5481]].
No external theorem is a premise. All words are read in chronological order;
inverse words start at the meeting value.

## The dyadic cut

Put U=9^l C. The first 3l+2 forward letters are (OOE)^l OE and end at

    Y=(3U-7)/2.

Indeed T_OOE(x)=(9x+5)/8, and the successive packet values are
2^(3(l-i)+1)9^i C-5 for 0<=i<=l. Before the last packet they have
the parity OOE. The endpoint 2U-5 is odd and its next value 3U-7 is
even, since U is odd. These are literal statements for the given integer.

For a suffix v of length L with q odd letters, the complete endpoint is

    Z=3^(2l+1+q)(n+5)/2^(3l+L+2)+gamma,
    gamma=T_v(-7/2).                                      (1)

The denominator of gamma is exactly 2^(L+1): its numerator starts odd
and remains odd under each formal forward letter. Suppose the inverse
word u of length L+1 sends gamma to the integer -R and uses k odd
letters. Every preceding shadow is 3-integral. To see this without an
extra assumption, a negative 3-adic valuation would persist under an
inverse E and decrease under an inverse O, so could never end at an
integer. At each inverse O the shadow therefore has residue two modulo
three, expressed using its denominator, which is prime to three.

Set s=2l+1+q-k>=0. Before every odd inverse the coefficient of n+5 in
(1) still contains a positive power of three. The actual integer and its
shadow have the same residue modulo three. Thus that inverse O is legal.
Inverse E produces a positive even integer; inverse O applied to a positive
integer of residue two produces a positive odd integer. Induction proves
all actual inverse steps, including their positivity. At the cut they give

    X=3^s C-R>0.                                         (2)

This is the integrality input: the same original positive integer has both
its actual binary word and all actual ternary inverse guards. A formal
adic branch alone has not been accepted as a source.

For R=1, the inverse O fixes the shadow -1 and multiplies X+1 by 2/3.
If s>=1, precisely s repetitions are legal and end at the positive odd
integer p=2^s C-1. Appending these s letters to u proves the first merger.

For R=5, 7, 10 the respective inverse cycles EOO, OEO, OOE send x to

    (8/9)(x+R)-R.

Their shadows follow the three points -5,-10,-7 in the appropriate
phase. Each cycle uses two odd inverses, whose guards remain legal while
the coefficient has the required powers of three. After b cycles, with
0<=2b<=s, (2) becomes 3^(s-2b)8^b C-R. This proves the second merger.
Its positivity also follows from the actual inverse induction, including
any small parameter values allowed by the original forward guard.

A binary guard is explicit for any given v. If r_v modulo 2^L is the
unique starting residue having parity word v (by the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only), then

    9^l C=(2r_v+7)/3 mod2^(L+1),

where division by three is modular inversion. This specifies an odd
class for C and is exactly the condition Y=r_v mod2^L. No independent
choice of a new source is made during the inverse construction.

## A fixed-point reset

Take v=EEEEO. Its shadow is 11/64. The inverse prefix u=EEOOOE has
six letters and three odd letters, and follows the exact table

    11/64, 11/32, 11/16, 1/8, -1/4, -1/2, -1.

Thus q=1, k=3 and s=2l-1>=1. The binary guard for v is Y=16 mod32,
equivalently U=13 mod64. The compiler gives

    n=2^(3l+1)C-5,
    p=2^(2l-1)C-1=(n+5)/2^(l+2)-1,
    T^(3l+7)(n)=T^(2l+5)(p).                            (3)

The full forward word is (OOE)^l O E^5 O. The full inverse word is
EEOOOE O^(2l-1). Since l>=1 and C>=1, p is a positive odd integer;
also p< n/8. There are no unhandled finite exceptional parameters.

For a positive odd x, write x+1=2^a3^b v with gcd(v,6)=1 and define
rho(pi(x))=2^(a+b)v=(x+1)(2/3)^b. If 3 divides n, then C is prime to
three, rho(pi(n))=n+1 and rho(pi(p))=p+1. Consequently

    rho(pi(p))/rho(pi(n))=(n+5)/(2^(l+2)(n+1))<1/6.

The bound follows from n>=11; equality would require n=11,l=1, whose
C=1 fails U=13 mod64. The two clocks in (3) total 5l+12, and
3l+1<=log2(n+5). Their cost is uniformly logarithmic in n.

The retained l=50,C=61 witness is checked against every intermediate
forward value and every odd forward canonical rank. Neither decreases
before the meeting. The shadow table crosses from positive values to -1;
a search restricted to negative shadows would miss this mechanism.

## Two packet lengths and an odd-run length

Let l,j,h>=1. Put b_h=3^(h+1) mod4, with b_h in {1,3}, and define

    A0=(1+2^(h+1)b_h)9^(-j) mod2^(h+3),
    M=2^(3j+h+4),
    U0=2^(3j+1)A0-1 modM.

Require C>0 odd and 9^l C=U0 modM. For the actual U=9^l C this means

    U+1=2^(3j+1)A, A odd and positive,
    9^j A-1=2^(h+1)B, B odd and B=b_h mod4.              (4)

Both valuations are exact. The first equality makes (OOE)^j E literal
from Y, and its endpoint is

    X=(3^(2j+1)A-5)/2,   X+1=3*2^h B.

The next h letters are O and end at 3^(h+1)B-1. The last condition
in (4) makes this divisible by four, giving the two final E letters.
The complete word is therefore

    w=(OOE)^l OE (OOE)^j E O^h EE.                     (5)

Here L=3j+h+3 and q=2j+h. Set

    tail_1=EEEEOO,
    tail_j=EEOE (OOE)^(j-2) OEEOO  for j>=2,
    u0=OE O^(h-1) tail_j.

This inverse prefix has length L+1 and exactly q odd letters. To check
its shadow return, write a=9/8. The shadow at X is

    x=(3/4)a^j-5/2.

The word O^h EE sends this to ((3/2)^h(x+1)-1)/4. The inverse prefix
OE O^(h-1) sends it to

    z=(x-1)/2=(3/8)a^j-7/4.

For j=1, z=-85/64, and EEEEOO sends it to -10. For j>=2, inverse
EEOE sends z to 2a^j-10. Each inverse OOE multiplies its shifted
coordinate by 8/9. After j-2 repetitions it is -239/32, and OEEOO
sends this through -85/16,-85/8,-85/4,-29/2 to -10.
Thus u0 returns the shadow to -10, without restricting its sign along
the way. The integer-shadow lemma proves all actual inverse guards.

Here s=2l+1. After l-1 inverse OOE cycles, two further odd inverses
give p=(3n-5)/4. Hence

    T^(3l+3j+h+5)(n)=T^(3l+3j+h+3)(p),
    0<p<3n/4.                                        (6)

For 3|n, rho(pi(p))<=p+1<3(n+1)/4. The case j=2,h=1 has U0=639
mod2048 and gives L5480.

The divisibility hypothesis is essential to this canonical-rank bound.
For l=j=h=1,C=535, the guards give A=301 and B=677, so (6) is a
literal merger from n=8555 to p=6415. However rho(pi(n))=5704 and
rho(pi(p))=6416. The value decreases while the canonical rank increases.

The guards bound the parameters and hence the cost. Put N=log2(n+5)
and D=log2 U. Then 3l+1<=N and D<4N/3. From (4), 3j<D. Also

    2^h<=X+1<(3/2)(9/8)^j U,

so h<1+D+j/4<1+13D/12; here (9/8)^4<2. The combined clocks in
(6) total 6l+6j+2h+8<2N+25D/6+8<8N+8. Thus all three parameters
are allowed to vary without losing the logarithmic cost estimate.

## Scope, mass and controls

For a multiple-of-three packet source the original weight 4/(n+1)^2 is
carried unchanged to its companion. Literal forward occupation along
the two words has signed boundary delta_n-delta_p. Reassignment does
not erase mass, and no unsigned terminal count replaces signed flux.
These families therefore fit the conditional finite-stage construction;
they do not prove extinction of its complementary original labels.

The compiler for an arbitrary v does not bound L. A global use requires
both a sufficiently inexpensive selector and a proof that every fixed
positive integer receives a terminating or rank-decreasing certificate.
Neither follows from the shadow return lemma or its finite tests.

The actual odd inverse is (2x-1)/3 with guard x=2 mod3. Changing to
3x-1 changes these to (2x+1)/3 and x=1 mod3; changing to 5x+1 gives
(2x-1)/5 and x=3 mod5. The native cycles through 5 and 17 for 3x-1
and through 13 and 17 for 5x+1 remain complete and nonabsorbing in the
evidence. No application of the plus-three guard to those maps is made.
