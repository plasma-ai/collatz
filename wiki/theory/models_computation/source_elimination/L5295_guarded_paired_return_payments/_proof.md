---
name: theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_proof
title: 'Guarded paired-return payments: proof'
desc: Literal paths, complete binary guards and exact rank inequalities establish the three payment families.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: 2026-12-09T08:21:53Z
---

# Guarded paired-return payments: proof

***

Use O(n)=(3n+1)/2 only on odd n and E(n)=n/2 only on even n.
For an odd head n, canonical normalization sends its shifted value n+1
to kappa(n+1)=(2/3)^v3(n+1)*(n+1). The resulting canonical head
reaches n by v3(n+1) odd steps. Hence this operation preserves a literal
common future; it does not assert a meeting at the old clock.

## Earlier incoming source

Suppose m=2^(k+2)u-1, k>=0, u positive odd, 3^k u=3 mod 4,
and x=(m-3)/4=2^k u-1>0. Then

    3m-1 -- EE O^k EE --> (3^(k+1)u-1)/4,
       x --    O^k EO --> (3^(k+1)u-1)/4.

The upper EE leaves 3*2^k u-1 and O^k leaves 3^(k+1)u-1,
divisible by four. The lower O^k leaves 3^k u-1, exactly 2 modulo 4;
E therefore leaves an odd input to the last O. All states are positive.
These formulas also verify the case k=0, with an empty odd block.

The initial overlap EOEEEO from U-1 gives upper 3m-1 for
m=(3U+31)/64. The two residues for m in the statement give k=10
and k=9 respectively, and 3^k u=3 mod 4. Thus the meeting clocks
from U-1 are20 and 19, and the incoming clocks are12 and 11.
Since m=1 mod 3 and m+1 is divisible by at least2^11, x is odd and
its rank is the already-canonical even unit Q=x+1. Therefore

    Q=(3^(i+1)w+95)/256,
    Q<R iff (256*2^i-3^(i+1))*w>95.

The coefficient exceeds95 for 3<=i<=10. It is negative at i=11
and remains so thereafter, since the competing ternary/binary ratio
increases by 3/2. This proves exactly the claimed range.

For R=191439588352=2^10*186952723, m=517470531583,
the source x=129367632895 has Q=129367632896<R and meets at
5594992203278. The original head R-1 uses30 steps, including its
initial ten odds, and x uses12. The prior restricted normalization
obstruction does not include this incoming O^10 EO word.

These m are odd. For the separate relation that m and 3m-1 co-orbit,
ordinary OE descent of 2m-1 already covers these guards. The present
consequence is original-rank payment, not additional coverage of that
different induction parameter.

## A later complete binary cylinder

For a word of length L and p odd letters, write its physical map as
(3^p x+b)/2^L. Induction on the letters computes b; final integrality
is equivalent to its unique native parity cylinder modulo 2^L. This
also follows by reversing the letters: each later division condition
reduces to the earlier one since powers of 3 are odd. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For the displayed W, L=36, p=18 and b=16795251878. Substituting
x=U-1 gives its guard U=66266770059 modulo 2^36 and

    z+1=(3^(i+18)w+85127308125)/2^36.

The constant 85127308125 has exact ternary valuation one. Hence so
does z+1, and Q=2(z+1)/3 is even and prime to three. Its odd head
maps to z by O. Positivity follows from the positive native original.
The complete price is

    Q=(3^(i+17)w+28375769375)/2^35,
    Q<R iff (2^(i+35)-3^(i+17))*w>28375769375.

The coefficient exceeds the right side for each integer3<=i<=13;
these eleven exposed integer comparisons are included in the evidence.
It is negative at i=14 and stays negative thereafter. This proves both
the payment and its exact failure range for this donor.

At i=11,12,13 the residues of w modulo 2^36 are241274545,
45893409339 and 15297803113, retaining gcd(w,6)=1. In particular
R=494130268160, U=42741061823115 has endpoint240961716509
and incoming Q=160641144340 at endpoint clock 36. Later clocks do
not change the threshold against which Q is tested.

This later payment is also visible by ordinary forward normalization.
Let t be the odd part of z and set
rho(z)=(2/3)^v3(t+1)*(t+1), its canonical forward rank.
If z is odd, v3(z+1)=1 gives rho(z)=Q. If z is even, its odd part is
at most z/2, so rho(z)<=z/2+1=(3Q+2)/4<=Q, since Q>=2.
Thus this guard already pays at its clock36 normalized forward state.
The earlier incoming word is the additional branch outside the old
finite normalization window; this later clause extends that window.

## A variable tail at every reserve

Let V=W with its last four E letters removed. It is

    V=EOEEEOEEOOOOOOOOOOEEEOOOEOEEOEEO,
    |V|=32, p=18,
    F_V(U-1)=(3^(i+18)w+C0)/2^32,
    C0=16407831389=2 mod 3.

For any even f>=i>=3, the complete native guard for V E^f is

    3^i w=1-16795251878*(3^18)^(-1) mod 2^(32+f).

The inverse is modulo the displayed power of two. This specifies an odd
residue for w; its infinitely many positive lifts include infinitely
many units modulo three. No limiting 2-adic object is being substituted
for an ordinary integer. Every guarded original follows the word.

At its endpoint z=(3^(i+18)w+C0)/2^(32+f), the number
H=2(z+1)/3 is an even positive integer, since f is even and
C0+2^(32+f)=0 mod 3. Thus H-1 --O--> z. Normalizing H-1 gives
Q=(2/3)^v3(H)H<=H and the stated literal incoming odd path.
Its full original price obeys

```text
H/R = (3^17/2^31)*(3/2)^i*2^(-f)
        + C0/(3*2^(i+31+f)*w) + 2/(3*2^i*w)
    <= (3^17/2^31)*(3/4)^i
        + C0/(3*2^(2i+31)) + 2/(3*2^i)
    <= 3826745185/25769803776 < 1/6.
```

The last bound substitutes i=3, since each of its three terms decreases
with i. Consequently Q<R/6 for every guarded source, with no upper
limit on i. The guard itself, not the inequality, remains the unsupplied
condition for an arbitrary original unit. The i=11 fixture above has
only four final E steps at this position and is paid by its separate
fixed-word clause, not by pretending it has f>=i.

Here H<R/6 also gives z+1=3H/2<R/4. Consequently ordinary numerical
and canonical forward descent already pay at this endpoint. The variable
clause removes the fixed reserve ceiling for these guarded tails; it does
not force a suitable tail to occur on every original.

## Controls and verification scope

The W guard fails after its EO prefix under3x-1 and 5x+1 at the
retained original. The earlier formula at k=0,u=3 has upper 32
--EEEE-->2 and source2 --EO-->2 in 3x+1; the latter endpoint is
1 or 3 for the two controls. Thus no generic word equality is imported
into their nontrivial cycles. One positive integer, its complete native
guard and original R are used at every induction comparison.

All arguments here are author-recorded. Exact evidence checks constants,
native examples and finite inequalities; the displayed algebra proves
the quantified families. Universal occurrence and C remain open.
