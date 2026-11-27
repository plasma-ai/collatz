---
name: theory/g2_divergence/L12993_paid_affine_return_blocks/_proof
title: "Two-return construction and complete payment"
desc: "Exact original values, causal source divisors, affine coefficients, primitive prices and terminal checks for L12993."
tags: []
sources: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T06:39:33Z
---

# Two-return construction and complete payment

This is an author-recorded proof of the finite statement in
[[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993]]. It uses exact
integer and rational arithmetic and the complete-price convention of
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]].
It imports no logarithmic estimate or infinite supplier theorem.

## Actual return centers

For a fixed ordinary positive source, write
2^t X_t=3^(s_t)n+C_t and P_t=3^(s_t)/2^t. For i<j, let L=j-i,
O=s_j-s_i, and let the actual segment map be
X_j=(3^O X_i+C)/2^L. Since Delta=3^O-2^L is nonzero,

    q_ij=(X_j-X_i)/(P_j-P_i),
    P_i q_ij=X_i+C/Delta,
    q_ij=2^j(X_j-X_i)/(3^(s_i) Delta).

If O>0, then Delta is prime to 6. Under this hypothesis, if q_ij>0
and g=gcd(|Delta|,non6(X_j-X_i)), its nonnative numerator and
denominator cores are

    U=non6(X_j-X_i)/g,   V=|Delta|/g.

In particular U divides an actual difference. The reduced leading at both
segment endpoints is V. These identities by themselves say nothing about
the price of acquiring the row from a previous one.

If O=0, the segment is all even, C=0, and q_ij=X_i/P_i. Its nonnative
cores are instead U=non6(X_i), V=1, and its local values X_i and X_j
have leading 1. For example, the segment 4,2,1 has L=2, Delta=-3 and
q_02=4. Applying the O>0 formula outside its hypothesis would give V=3,
whereas both endpoint leadings are 1. The exact replay includes this control.

On the stated source, both segments 14..17 and 56..59 have word1101 and
map x to (27x+23)/16. Direct prefix evaluation gives

    U0=13529602054643933915219999,
    11X_56+23=2^13 U0,
    q0=q_(56,60)=2^69 U0/(11*3^40),
    G=70582147481,
    (q_(14,18)-q0)/q0=-G/(2^42 U0).

Both segments have O=3, so the prime-to-6 formula applies. The two
occurrences are distinct affine returns, rather than multiple
repetitions of one local segment. Both are observed before the initial
payment at71.

## The two schedules

Put qA=q0(1-5/2^23) and qB=q0(1-1/(2^8*3^8)). The first schedule ends
at qC=q0(1-48577/3^16); the second ends at
qD=q0(1-10780465/3^28). Their cumulative values and consecutive ratios
are exact. In both schedules the first two ratios are

    qA/q0=8388603/8388608,
    qB/qA=1487503360/1487503359.

The final ratios are

    qC/qB=32768/32805,
    qD/qB=122037469184/122037454035.

Thus the nonnative ratio cores (R0,S0) are (11507,1), (45395,311),
then either (1,5) or (3637,35). The initial planting supplies 311; the
next edge supplies 5 and 7. Both later edges therefore consume divisors
of their actual incoming numerator. Cancellation leaves denominator core11.

All four originals are distinct in either schedule. Their unordered
primitive absolute triples are, respectively,

    (5,8388603,8388608),
    (1,1487503359,1487503360),
    (37,32768,32805) or (15149,122037454035,122037469184).

They are also distinct in either schedule. No comparison is degenerate.

## Causal affine coefficients and source support

Writing every outgoing as q0+lambda(q_(14,18)-q0), the weights for qA,
qB and qC are

    5*2^19*U0/G,
    2^34*U0/(3^8*G),
    48577*2^42*U0/(3^16*G).

The qD weight is 10780465*2^42*U0/(3^28*G). The identities follow by
substitution in the normalized return difference above.

The initial core has the whole dividend non6(X_60-X_56)=U0. The coefficient
denominator is supported before the first payment because

    G=106537*662513,
    106537 | X_39-X_18,   662513 | X_56-X_22.

For qC, the remaining numerator support is

    48577=31*1567,
    31 | X_10-X_1,   1567 | X_94-X_23.

The initial and next outgoing factor supports include

    11507=37*311,
    37 | X_9-X_4,   311 | X_41-X_7,
    45395=5*7*1297,
    5 | X_2-X_0,   7 | X_4-X_0,   1297 | X_43-X_21.

These product identities need no primality premise. For both schedules,
the exact checker additionally strips supported prime powers from each
entire outgoing numerator and each coefficient numerator and denominator,
using every actual nonzero difference observed by that edge. The only
additional permitted coefficient-denominator prime is the fixed initial
denominator factor11. It checks the qD factors in the same way. Support of
the coefficients and support of the outgoing numerator are separate tests;
addition alone does not preserve prime support.

## Complete price and transport

A rational original q=E/A determines the primitive integer original (A,E-An).
At time t its primitive transported row is obtained by dividing

    (2^t A, 3^(s_t)(E-An)-A C_t)

by the gcd. For consecutive rows (a,b),(c,e), put
N=aX+b, N'=cX+e and h=gcd(cN,aN'). Their primitive comparison triple is

    (cN/h,-aN'/h,(aN'-cN)/h).

If CS is the product of its three non6 parts, then

    Jstar=CS*h/(ac).

This formula charges all coefficients and powers after the full primitive
gcd. The retained integer original pairs in `evidence/assets/affine_blocks.json`
are checked using this formula, not just their nonnative ratio cores.

For the qC schedule, the incoming/outgoing leadings at the three cuts are
(44,369098752), (3170534137668829184,96757023244288), and
(3096224743817216,94489280512). Its final leading at112 is755914244096.
The checker computes the exact leadings and prices for both schedules and
verifies a^2,c^2<=X^3, 0<N/a,N'/c<=2X, max(N/a,N'/c)>=X/2,
4Jstar<X and Jstar^16<=X^15. The next edge checks each intermediate row's
next-cut body; a separate check pays the final outgoing at112. It also
reconstructs all actual prefixes from the one fixed positive n.

## Scope and verification record

The statement is finite and author-recorded. Its required exact inputs are
the two schedules and their coefficients, not stored success output or a
discovery log. `evidence/util/witness.py` replays them directly from primitive
originals without importing the search bank; `evidence/main.py --quick`
executes this whole replay, checks the return-core formula on both basis
segments, and checks the all-even control separately. The full evidence
entry point also rebuilds the
separate finite producer tests described in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/affine_return_blocks|the affine source-weight investigation]].

All original evaluations and source differences belong to the same positive
integer. The rational q values are not new ordinary starting integers and
give no smaller divergent H2 source. Whole H2 and global leastness have not
been used to force these choices. Arbitrarily long schedules from a fixed
initial payment remain an open, target-equivalent input.
