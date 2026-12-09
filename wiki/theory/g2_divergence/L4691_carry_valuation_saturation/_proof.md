---
name: theory/g2_divergence/L4691_carry_valuation_saturation/_proof
title: Proof of carry valuation saturation
desc: Mandatory denominator cancellation and a positive three-divisible counterfamily with a full future cutoff.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-12-09T08:21:53Z
---

# Proof of carry valuation saturation

***

Use T(n)=(3n+1)/2 on odd n and n/2 on even n, d(n)=v2(n+1),
J9(n)=(n+1)^9/2^(8d(n)), and D(n)=sup_(s>=0)(3d(T^s n)-2s).
The two orbit sources below are fixed positive integers; auxiliary residues may be zero.

Let v2(a0)=-k, k>=1. Since odd-count changes multiply by powers of three,
v2(a_t)=-k at every clock. If d(x_t)<k, then

    v2(a_t(x_t+1)) = d(x_t)-k < 0,
    v2(y_t+1) >= 0,
    v2(b_t) = d(x_t)-k.

Thus v2(2^k b_t)=d(x_t) automatically. In particular the
v2(256b_t)<=2 test is automatic throughout every depth-two input stretch.
Equal valuations are therefore the usual case, not an exceptional cancellation.

To see the lost information, write

    a_t=P/(2^k Q),  b_t=N/(2^k Q),  P,Q odd.

When d=d(x_t)<k, both P(x_t+1) and N have valuation d, while

    P(x_t+1)+N = 2^k Q(y_t+1).

The output depth is the excess valuation of this SUM. Neither summand's
valuation bounds it. Both integer coordinates and their cancellation must
remain in any repaired charge.

### Positive, originally paid counterfamily to the finite inference

For S>=2 take the binary word (110)^S followed by 6S zeros, of length 9S.
Let r be its least nonnegative parity residue, and let k in {1,2,3} be the
least lift making n=r+k*2^(9S) divisible by three. Put

    h=3S-2, m=2^h-1, a0=129/256.

The same original m is positive and paid, since J(m)=2^h<n+1<=J(n).
The input has full D(n)=6. Before 3S its depth is at most two; the next 6S
steps are even. At clock 9S its value is below 4*9^S by the elementary
binary-lift endpoint bound. Its shifted cube is at most 125*729^S,
which is below 2^(18S+6). Since z_(t+1)<=3z_t/2 for z=x+1, the
shifted cube divided by 2^(2t) decreases by a factor at most 27/32 at
every step. This cutoff bounds the entire remaining future score by six. The initial score is six.

The input also keeps J(T^t n)>=J(n) throughout its first 3S clocks: each
complete I expands the value, the intermediate values are larger, and every
depth is at most two. Meanwhile m has h initial odd steps. Its initial carry
is negative, and throughout those odd steps

    b_(t+1) <= (3/2)b_t < 0.

Yet v2(256b_t)=d(x_t)<=2 while D(m)>=3h tends without bound. Exact replays
used S=6,12,24,48,96, giving output initial depths 16,34,70,142,286.
Every replay retained the same prescribed Mersenne source and a three-divisible
input with certified full D=6.

This refutes a uniform finite full-depth bound from the proposed valuation
and finite negative-carry data. It does NOT refute a theorem with a genuinely
cofinal negative-carry premise or complete component minimality: those
hypotheses have not been established for this family. The repaired supplier
must control the excess cancellation, not the saturated valuation.


## Endpoint estimate and controls

For a word of length L with o odd letters and least residue r<2^L,
T^L(r)<3^o. Induct on the word. The two lifts of a length-L residue have
endpoints z and z+3^o. The endpoint of the chosen next parity is below
3^o after an even step, and at most (3(2*3^o-1)+1)/2<3^(o+1)
after an odd step. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The length-zero case is r=0. A lift by k*2^L adds
k*3^o; k<=3 gives the bound 4*9^S used above.

The valuation identity itself is local and survives analogous affine maps;
it is not a divergence theorem. The full input D certificate uses the
literal ternary inequality 27<32, which does not hold with multiplier five.
No cofinal or minimum property is inferred from the finite family.
