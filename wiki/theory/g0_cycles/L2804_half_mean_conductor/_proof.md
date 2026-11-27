---
name: theory/g0_cycles/L2804_half_mean_conductor/_proof
desc: "Proof of the denominator identity, preserved conductor, short-period arithmetic certificate and repeated half-mean obstruction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2804_half_mean_conductor/_proof

***

Every rational unit-forcing cycle has a reduced odd denominator b prime
to 3, since b divides its word determinant 2^A-3^K. Literal iteration
preserves that reduced denominator. All its odd phases therefore have
numerators prime to b and odd in the ordinary sense.

For the displayed source arc, 2^a*X_j=3^k*X_i+C_u. Hence

    s=[(2^a+3^k)*N_i+b*C_u+r*b*2^(a+1)]/[b*2^(a+1)].

The numerator N_i is prime to b and powers of two are units modulo b.
Both source numerators are odd, so their mean is 2-adically integral and
has no factor of two in its reduced denominator. Reduction therefore gives
exactly b/gcd(b,2^a+3^k), independently of the integer offset r. For a positive
2-adically odd seed n/b', gcd(3*n+b',b')=1, since gcd(3,b')=1. Division by
powers of two preserves that denominator at every literal step.

## Exact arithmetic certificate

Set p=186793 and b0=2428309=13p. Trial division through 432 proves p prime.
Modular powers give

    ord_p(2)=46698=2*3*43*181, 3=2^6228 modulo p.

For the order certificate, 2^46698=1, while the powers with exponents
46698/r for r=2,3,43,181 give 186792,43048,2428,147601. The least
nonnegative residues 6228k modulo 46698 for 1<=k<=14 are

    6228,12456,18684,24912,31140,37368,43596,
    3126,9354,15582,21810,28038,34266,40494.

A positive cycle of denominator b' dividing b0 has every phase at least
1/b0. Multiplication of its rows gives

    2^A=product_i(3+1/X_i) <= (3+b0)^K < 2^(22K).

If p divides b', then p divides 2^A-3^K. For 1<=K<15, each listed
residue exceeds 22K, so no positive A in the permitted range exists.
For K=15 the residue is 24; A<330 then forces A=24.

Since 2^23349=-1 modulo p, the least residues of 6228k+23349 for
1<=k<=14 are

    29577,35805,42033,1563,7791,14019,20247,
    26475,32703,38931,45159,4689,10917,17145.

All exceed 23. A proper arc in a (15,24) positive-exponent word has
1<=k<=14 and k<=a<=k+9<=23. Thus 2^a+3^k cannot be zero modulo p.
The executable check recomputes these order conditions and all proper arc
intervals using exact integer arithmetic.

## Induction on admitted returns

The literal source word (1^12,2,3,7) has determinant b0, all phases of
reduced denominator b0, and primitive period 15. The distinct exponent 7
rules out a repeated presentation. Its base point is 14455403/b0.

Suppose the current cycle has period 15, total 24 and denominator dividing
b0 and divisible by p. The proper-arc certificate and denominator formula
show that every integer-offset half mean retains p and has denominator
dividing b0. Every literal transient preserves that denominator. Any positive
returned cycle of no larger primitive period must again have period 15 and
total 24 by the preceding bound. This proves the inductive hypothesis and
hence the conclusion for any finite sequence. No maximum restriction or
transient-length cap was used.

The proof is self-contained. The period certificate also appears in L2392,
whose dyadic-difference hypothesis is not used here. Ordinary sources have
denominator one and are outside the stated repeated-control domain. The
multiplier-power construction of L2803 has an auxiliary denominator divisible
by 3, so it need not preserve the odd denominator under its clearing steps.
