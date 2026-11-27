---
name: theory/g0_cycles/L10819_native_fixed_density_minimum_supplier/_refutation
desc: "The native cycle through 187 refutes same-density minimum descent even with normalized minimum above 33 and density below eight fifths."
tags: []
sources: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T03:54:00Z
---

# theory/g0_cycles/L10819_native_fixed_density_minimum_supplier/_refutation

***

Take c=5 and the word

    e=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).

Its successive odd states are

    187,283,427,643,967,1453,1091,1639,2461,
    1847,2773,2081,781,587,883,1327,1993.

Each next state is (3x+5)/2^e_i, including the return to 187. The 17
states are distinct, so this cycle is primitive. It has K=17,A=27 and
minimum m=187. All states exceed 5, m/c=187/5>33, and
3/2<27/17<8/5. Its determinant is 5077565 and numerator gcd 1015513,
so its unit-forcing rational presentation has denominator 5.

For every odd seed 1<=z<187 iterate the deterministic map

    F(z)=(3z+5)/2^v2(3z+5)

until a repeated state. The exact input file
`native_187_trajectories.json` in the research evidence retains all 93
paths and their terminal cycles. The replay independently generates every
path from its integer seed, checks it against the retained one, and checks
the actual exponents. Every path closes after at most 42 distinct states;
no state exceeds 15385. The distinct terminal cycle minima are
1,5,19,23,187,347. Those with minimum below 187 are precisely the cycles
through 1,5,19,23, with densities 3,2,5/3,5/3. None has density 27/17.

If any positive odd integer native cycle of minimum below 187 and density
27/17 existed, its least state would be one of these 93 seeds. Its
deterministic orbit would be the cycle itself, contrary to the exhaustive
finite classification. This reduction proves nonexistence at every period,
not merely below a tested period bound. It refutes the stated supplier.

Equivalently no positive unit-forcing rational target whose denominator
divides 5 has the same density and minimum below 187/5: multiplying it by
5 would give the forbidden native target. This excludes neither an
ordinary-only supplier nor a target with a changed density or a new
denominator. In particular (19,31,49), with density 5/3 and all states
above 5, is an actual smaller native target when the density is free.

**Verification record.** Author-recorded finite certificate and the
all-period reduction above. There is no independent verification. The
certificate checks exact trajectories rather than a cached success count;
an exhausted termination guard fails the replay.
