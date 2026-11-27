---
name: theory/g0_cycles/literal_compensation/L10637_binary_packet_descent/_proof
desc: "Complete author argument and exact scope for L10637."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10637_binary_packet_descent/_proof

***

Let

    P=2211, Q=22112, P'=2121, Q'=12122,
    T_b(X)=(697X-1305b)/1024.

For every positive integer 3x+b source whose FULL PRIMITIVE word is a
cyclic concatenation of P and Q, replace P by P' and Q by Q'. The target
is positive, integral, literal and closed, has the same presented counts,
and has smaller maximum. At b=1 it is nontrivial; original rank decreases.

The exact block maps are

    L_P=(81X+143b)/64,   L_P'=(81X+119b)/64,
    L_Q=(243X+493b)/256, L_Q'=(243X+319b)/256.

Direct substitution proves T L_P=L_P' T and T L_Q=L_Q' T. They concatenate
through every block and the last seam. Since the source is positive and b>0,
its whole multiplier is below one. The target has the same multiplier and
positive forcing, so its fixed point and all phases are positive.

At one integer source phase T(X) is dyadic. The complete target's denominator
divides D=2^A-3^K, coprime to six, so that target phase is an integer.
For each rotation the cyclic formula and forward dyadic iteration force
integrality; the cyclic numerator, D and b are odd, so every phase is odd
and every exponent is exact. This uses one closed ordinary source at b=1.

For the strict maximum comparison it is enough to take b=1. Every internal
target prefix of P' composed with T is strictly below the source input X
for every X>0: each has slope <1 and negative constant. For Q', compare
its five prefixes (including the empty prefix) to source phases numbered
(0,4,0,4,0) within Q. Every difference has positive slope and positive
constant. The two comparisons not using phase zero are

    source_phase_4 - target_phase_1 = (501X+7467)/2048,
    source_phase_4 - target_phase_3 = (1917X+48291)/16384.

The checker retains all nine differences. Thus each target phase is below
an actual source phase, so the global maximum decreases. This proof does
not need the half-line restriction used during discovery. Target words
contain 1, so an ordinary target cannot be the fixed odd cycle 1. Its
primitive period is at most the source's ORIGINAL primitive period.
If maximum is taken over shortcut phases, it equals (3M+b)/2 for odd
maximum M, so the same strict comparison proves that version of the rank.

Every P or Q begins with exponents (2,2,1). The four actual source phases
give the mass-one signed relation

    T_b(X0)=(2861 X0-489 X1+2940 X2-3264 X3)/2048.

All four coefficients are nonzero and sum to one. A positive P/Q source
must contain Q because P expands, hence has at least five primitive phases;
the four indicated actual phases are distinct.

The family has original coprime totals and unbounded rational minima, so
its relevance is not confined to small rational points. Put
lambda=81/64, mu=243/256, h=143/17, z=493/13. For P^m Q^n,
q=lambda^m mu^n<1, its initial point is

    x=[h(q-mu^n)+z(1-mu^n)]/(1-q).

The ratio log(lambda)/(-log(mu)) is irrational by unique factorization.
Taking odd n and m=floor(n/r), r this ratio, gives errors n-rm arbitrarily
small and positive by irrational rotation. Divide m,n by their common
(odd) factor: n stays odd, the error still tends to zero, and both
reduced integers tend to infinity. Then q approaches one from below and
x tends to infinity. For coprime m,n with odd n, gcd(4m+5n,6m+8n)=1.
All packet boundaries are at least x, and every source prefix slope is
at least 9/16, so the cycle minimum also tends to infinity.

The small coprime fixture P Q^5 has counts (29,46), conductor
1738366812781 and minimum 413256938339131/1738366812781. Source and target
maxima are respectively 1183448017286381/1738366812781 and
1069276049358989/1738366812781. This is a rational/native fixture, not a
nontrivial ordinary cycle.

The required negative, minus, multiplier-five and offset-59 controls
are replayed in the shared evidence. None parses in this two-packet
grammar. Replacing multiplier three by five breaks the chart identities.
Positivity of both the source and forcing is used in the proof.
