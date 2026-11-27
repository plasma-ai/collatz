---
name: theory/g1_tower/L3910_negative_pair_bank_contraction/_proof
desc: Proof with exact source, conductor and scope qualifications.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# theory/g1_tower/L3910_negative_pair_bank_contraction/_proof

***

Use shortcut T and Y=x+1, with shifted branches 3Y/2 and (Y+1)/2.
The elementary conductor argument of
[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_index|L3903]]
is used only to pass from an integral affine source to the complete literal
word: each intermediate value lies in both Z[1/2] and Z[1/3].

## A universal bank for two consecutive odd runs

For D,E>=1 put

    w=1^D 0 1^E 0,
    a=100 1^D 00 1^(E-1) 0.

Then s(a)=s(w)=D+E, |a|=|w|+3, and

    F_a(8Y-2)=F_w(Y).

Indeed F_100(8Y-2)=3Y. If Y1=F_(1^D0)(Y), then
F_(100 1^D 00)(8Y-2)=(3/2)*Y1; the remaining E-1 odds and final
even therefore agree with the original E odds and final even.
At an ordinary realizer every reverse state is integral by the elementary
dyadic/ternary intersection argument. Its shifted bank 8Y-2 is positive.

If 729 divides 8n+6, prepend six inverse odds. The new original source is

    U=64*(8Y-2)/729,
    u=(512n-345)/729,
    lambda=512/729<1,
    T^(D+E+11)(u)=T^(D+E+2)(n).

The guard is n=546 mod 729. Every positive odd n in this class has
u>0 and u<n. This n has v3(n)=1; the excess six therefore lies outside
the odd-budget barrier proved in [[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_index|the deep-block odd-budget barrier]]. For D,E>=3 these
are literal examples on its deep-ramp word class, with an excess head
that succeeds where every S<=s+v3(n) head is ruled out.

The source cell is explicit. If r_w is the least positive binary realizer
of w, let R0 solve r_w+2^|w|*R0=546 mod 729. Then every

    n=r_w+2^|w|*R0+729*2^|w|*R,       R>=0,

has the displayed paid head. This describes different finite sources,
not the zero cell of an unspecified fixed H1 source.

## Repair of the odd-core-seven specialization

Set n=7*2^D-1. Its guard reduces to

    28*2^D=1 mod 729.

D=90 mod 486 suffices: direct modular arithmetic gives the equality
at D=90 and 2^486=1 mod 729. No claim of a primitive root is needed.

For any E>=3 choose r=1 if E is odd and r=3 if E is even. Prescribe an even D modulo 2^(E+1)
so that

    7*3^D+1=2^(E+1)*r mod 2^(E+3).

The powers of 9 exhaust the residues 1 mod 8 at this modulus: induction
gives v2(9^(2^a)-1)=a+3, proving the order and cardinality assertion.
This determines an even D class. Combine it with D=90 mod 486 by CRT;
the common divisor of the two moduli is 2 and both classes are even.
Increasing D by their common period makes D arbitrarily large.

The resulting ordinary n has literal prefix 1^D 0 1^E 0 1, and the new
negative bank with six pure inverse odds contracts it. Thus both D and E
can tend to infinity in this family of finite tests. The [[theory/g1_tower/L3906_seed_bank_pure_price_obstruction/_index|positive-seed family]] remains obstructed on precisely these sources. The negative bank lies outside that obstruction.
The seed-seven expression 9*(7-7)/4096 remains zero.
