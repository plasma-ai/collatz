---
name: theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/_proof
desc: "Exact quarter-head identities, native binary guards, canonical rank coefficients and ordinary-source compositions."
tags: []
sources: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:50:00Z
---

# theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/_proof

***

Use E(x)=x/2, O(x)=(3x+1)/2 on their native parities. For positive x,
rho(x) is (u+1)*(2/3)^v3(u+1), where u is the odd part. Let
U=3^J*w, n0=2^J*w-1, p0=2^(J-2)*w-1, with gcd(w,6)=1.
The initial native words O^J and O^(J-2) reach U-1 and U/9-1;
their original ranks are R0=2^J*w and R0/4.

## The fifteen-letter clause

The complete head words are

    W=EOEOOEEEEEOEEEO,
    V=EOEEOEOOOOEEOEE.

Their exact affine maps satisfy

    W(U-1)=V(U/9-1)=(3^5*U+19735)/32768.

On U=37811 mod65536 both words are native and the endpoint is odd.
This can be checked on a positive representative divisible by9; adding
9*65536 preserves all input parities, so it holds on the full integral
class. Equivalently, the first five words EOEOO/EOEEO reach
(27z-10,z), z=(U+13)/32. On z=1182 mod2048 the remaining ten
words EEEEEOEEEO/EOOOOEEOEE meet at (243z+518)/1024, odd.

At the six terminal odd checkpoints, including the pinned endpoint, their
canonical ranks are alpha*U+beta with the following exact coefficients:

| alpha | beta |
| --- | --- |
| 1/2 | 1/2 |
| 3/8 | 7/8 |
| 3/8 | 7/8 |
| 27/1024 | 1055/1024 |
| 81/16384 | 17501/16384 |
| 81/16384 | 17501/16384 |

To obtain each row, iterate an affine numerator a*U+c over a denominator
2^t, evaluate s=v3(c+2^t), then use
alpha=(a/2^t)*(2/3)^s and beta=((c+2^t)/2^t)*(2/3)^s.
Here U is divisible by3^J and all these carry valuations are at most1,
so the valuations are exact for J>=14. Every beta is positive, and

    (81/16384)*(3/2)^14=3^18/2^28>1.

Thus every terminal odd rank exceeds R0. The odd endpoint controls every
preceding even run. The initial O prefix has rank R0 until its even
head, so no earlier source rank falls below R0. The original clocks are
J+15 and J+13. The unchanged atom2^(-J)*w^(-2) has literal correction
boundary delta_n0-delta_p0 and length2J+28. Summing over all J>=14 and
positive w bounds its total cost by

    [sum_(J>=14) (2J+28)*2^(-J)] * [sum_(w>=1) w^(-2)]
       < (29/4096)*2=29/2048.

Restriction to the actual congruences and coprime cores only reduces this sum.

## The orientation-changing clause

Starting from x=27z-10, z=38910 mod131072, the seventeen-letter words

    A=EEEEEEOOOOOEOEOOE,
    B=EOOOOOOOOOOEOEEEO

satisfy B(z)=3*A(x)-1. Append the native merger tails to give

    W=EOEOOEEEEEEOOOOOEOEOOEEOEEOEOOOEE,
    V=EOEEOEOOOOOOOOOOEOEEEOOEEOEEEEOEO.

Both have length33. If W(x)=(a*x+c)/2^33 and V(x)=(b*x+d)/2^33,
then b=9a and c-a=d-b=11399970445. Hence their head values agree.
The strong guard is U=5709692851 mod2^34. Direct native iteration on
the corresponding class divisible by9 proves the word guards and odd
endpoint exactly as above.

The same affine checkpoint calculation gives positive beta throughout,
minimum alpha=14348907/2^32, and

    (14348907/2^32)*(3/2)^15>1.

All carry valuations are below15. Thus J>=15 gives no earlier source
rank reduction. The original clocks are J+33,J+31, and the final donor
still has rank R0/4. The exact checkpoint coefficient table is retained
as an input and recomputed by the evidence. The signed boundary remains
delta_n0-delta_p0; the atom is unchanged.

## A composition with a smaller original rank

Let k>=5, k=5 or11 mod18, and set

    R=(2^(k+3)-4)/9, n=R-1, m=R/2-1, p=2^(k-2)-1.

Then R=4 mod8 and is a ternary unit, so rho(n)=R and rho(m)=R/2.
The native paths are

    n --OOE-->2^k-1 --O^k-->3^k-1,
    m --OEEO-->2^(k-2) --E^(k-2)-->1.

The old companion first reaches1 at k+2; the source head clock is k+3.
The initial two odd source ranks are R, using
v3(2^(k+1)-1)=2. Every odd point of the following long O run has
rank2^k>R. Its terminal even head has the rank of the next odd point.
The old companion's first hit therefore gives no rank payment to n.

For the fifteen-letter clause, binary lifting of U=3^k gives
k=5589 mod16384. Intersecting the two required k mod18 classes yields

    k=87509 or136661 mod147456.

The smaller original p has rho(p)=2^(k-2)<R. It reaches the second
head at k-2, so the literal original clocks are k+18,k+13.
For the thirty-three-letter clause the same lifting gives

    k=8059355861 or33829159637 mod38654705664,

and the original clocks are k+36,k+31. The terminal rank estimates
above apply with J=k,w=1, proving ranks above2^k>R. The unchanged
rank threshold is R, not the incoming head supplier's rank2^k.

These original sources have canonical i=2 and w=R/4, hence atom4/R^2.
For the fifteen-letter clause its weighted length is below
16*(2k+31)*4^(-k), since R>2^(k-1). No terminal flux or source
atom is dropped when changing from m to p.

## Scope and controls

All guards concern the same positive original and its literal native
words. No density or infinite adic branch supplies occurrence.
Each original source is3 mod4 and begins OO for3x+1; its second letter
is E for3x-1 and5x+1. The four complete positive control cycles are
preserved by the accompanying research evidence. These clauses cannot
be applied to them as false absorptions.

Neither clause covers its complementary guards. In particular a finite
return grammar after the orientation change is incomplete, as shown in
the [[research/models_computation/recursive_source_guards/_native_steering_gap|native exit analysis]].
The theorem supplies infinite guarded families, not fixed-original
exhaustion or a solution of the conjecture.
