---
name: theory/g0_cycles/literal_compensation/L10639_isolated_one_packet_descent/_proof
desc: "Complete author argument and exact scope for L10639."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10639_isolated_one_packet_descent/_proof

***

Define the source and target packets and their common chart by

    u=12, v=122,
    P=uuvv=1212122122,
    R=uvuv=1212212122,
    T_b(X)=(499X+135b)/472.

For every positive closed source word in the packets {P,u}, replace each
P by R and keep each u. Direct calculation gives

    L_u(X)=(9X+5b)/8,
    L_P(X)=(59049X+148813b)/65536,
    T L_u=L_u T,       T L_P=L_R T.

Hence the target word closes exactly, with the same K,A, for any packet
order. T is positive on positive X,b. This is an explicit source-word
rewrite; it does not first search for a target and then represent it.

Let z=148813/6487. The P map contracts to zb and u(X)>X for X,b>0.
A positive cyclic source must contain P, since a string of u packets
expands with positive forcing. Every packet-boundary value is at least
zb: if a least boundary were below zb, both increasing maps would send
every boundary to something strictly above that least one. Let B be the
largest boundary. Its next packet must be P, since u(B)>B. The actual
source therefore contains the fifth P-prefix value

    O(B)=(243B+319b)/128.

For every target prefix f of R or u, the difference O(X)-f(T_b(X)) has
positive slope. The largest threshold at which one of these differences
changes sign is 35951b/4893, which is below 8b and hence below zb. All
twelve exact affine differences are in wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/assets/pairing.json; the
checker verifies them at zb, together with positivity of each slope.
Every other source boundary is at most B, and all target prefix slopes
are positive. Thus every target phase is strictly below O(B), an actual
source phase. The target maximum is strictly lower. This is why the
chart's slope 499/472>1 is harmless here.

The complete target has exponent 1 and is nontrivial. Once it is ordinary,
primitive reduction applies: a primitive target has at most the original
odd period, and equal odd periods have strictly smaller maxima. The full
shortcut maximum is (3M+b)/2 for odd maximum M.

## Admission and four actual phases

The nonsmooth denominator is 472=8*59. For an ordinary source, every
target coordinate belongs to Z[1/6,1/59] by the explicit rewrite and also
has denominator dividing D=2^A-3^K by full closure. Therefore

    59 does not divide D

is sufficient for integer admission. More generally, for any rational
source this guard gives target-conductor containment. This is an actual
admission argument **after exact closure**, not the false claim in
the assertion that congruence modulo D alone supplies a seam, refuted in L10636.

If the source has s P packets and r singleton u packets, put t=2s+r.
Then

    K=2t+6s, A=3t+10s.

Modulo 59, 2^10/3^6=1, and 2^3/3^2=14 has order 58. Thus

    59 divides D if and only if 58 divides t.

In particular the guard holds whenever A is odd. Since K is even, this
includes **every source in this language whose original count gcd is odd,
including all coprime totals**. Even-even totals are also covered except
for the explicitly identified t congruence class; they have not been
discarded as a condition of the whole target.

There is also an exact phase test inside that exceptional count class.
At an integral packet boundary x, the source prefix 12 implies
8 divides x+5b. Since

    T_b(x)+5b=499(x+5b)/(8*59),

the uniform target is integral if and only if 59 divides x+5b. Forward iteration from the admitted seed only introduces powers of two
in denominators; the closed target makes every denominator divide the odd
D. Thus all phases are integers. Since b and every cyclic numerator are
odd, the phases are odd and all exponents are exact. Both P and u
preserve this residue condition. Thus the still-unadmitted ordinary cell
requires **both** 58 dividing t and x not congruent to -5 modulo 59;
the count exception alone is not a failure theorem for every source in it.

The chart can be converted to a genuinely dyadic higher-support relation
using the actual source return. Write its unit-forcing phase as x=N/D
(at forcing b the phase is bN/D), and choose an
integer h with hD congruent to 499 modulo 59. Since the explicit target
carry obeys 472N'=499N+135D, both coefficients in

    T_hat(X)=[(499-hD)X+(135+hN)b]/472

are dyadic. At the source phase T_hat and T agree; T_hat differs from T by
h*2^A/472 times (L_w(X)-X). It also intertwines the two complete affine
returns: their multipliers agree and T_hat maps one fixed point to the
other. A negative representative h makes its slope positive if desired.
Transporting T_hat by every source and target prefix gives interfaces in
Z[1/6] and proves both incident equations and the final seam.

For T_hat(X)=aX+c b, the first four actual source phases begin with
exponents 1,2,1. Their coefficients

    ((3-a-3c+3d)/2,
     (5a-c-5)/2-d,
     2(c-a+1)-3d/2,
     d)

sum to 1 and give T_hat. Choose d from {1,2,3,4}; at most three choices
make one of the first three entries zero. Hence a nonzero four-phase
dyadic law always exists. This construction depends on the already-given
source's D,N, not on a proposed target oracle. The explicit word rewrite
and the maximum argument precede it.

The family is not bounded in minimum or restricted to a nonprimitive
repetition. For P^m u^r, let lambda=59049/65536<1, mu=9/8>1 and
q=lambda^m mu^r. Choose coprime m,r with r odd and q approaching 1 from
below; irrational rotation followed by common-divisor reduction gives
such pairs. The log ratio is irrational because the count determinant
of P and u is -2. The smallest packet boundary, immediately after the
P^m run, is

    [z+5q-(z+5)lambda^m]/(1-q),

which tends to infinity. Fixed positive prefix slopes again give
unbounded odd minima. The counts (10m+2r,16m+3r) are coprime for these
pairs. The exact fixture P^8 u^7 has counts (94,149), minimum between
1688 and 1689, and a strictly lower target maximum. It is rational,
not an ordinary cycle.

## Controls and finite replay

The script wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/util/pairing.py checks all 206 positive packet strings of at
most eight packets, full target returns, exact maximum descent, guarded
conductor containment, dyadic return corrections and the four-phase law.
It also checks the order-58 statement without numerical logarithms.

The 3x-1 cycle through 5 and the negative 3x+1 cycle through -5 **do**
parse: each is the u word. They are fixed by T_b, giving no strict descent.
The proof above excludes a positive all-u cycle only when both b and the
phase are positive. Thus these controls expose the precise sign use, and
their coprime totals have not been hidden behind a parity restriction.
The cycles through 17, both 5x+1 controls, and both offset-59 sources do
not parse. For multiplier 5 the commuting u identity has nonzero constant
defect -1053b/1888, and the P identity also fails. The retained native
125,191,233,295 and 53 controls do not parse. The script records each
individual control result rather than inferring control passage from an
even-even hypothesis.
