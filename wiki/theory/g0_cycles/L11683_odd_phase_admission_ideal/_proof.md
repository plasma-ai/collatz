---
name: theory/g0_cycles/L11683_odd_phase_admission_ideal/_proof
desc: "Odd phase combinations are nonzero and have exact minimum unit-cleared size equal to the admission gcd."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11683_odd_phase_admission_ideal/_proof

***

Write P_i=sum_(j<i) a_j and

    C_0=sum_(i=0)^(K-1) 3^(K-1-i) 2^P_i,
    2^a_i C_(i+1)=3 C_i+D.

The first summand makes C_0 odd, and its last summand makes it prime to
three. Rotation gives the same properties at every phase. D is prime to
six. The recurrence therefore gives gcd(D,C_i)=g independently of i.
An odd coefficient sum makes N odd, hence numerically nonzero even when
phases repeat. Ordinary admission D|C_0 propagates to all phases; it then
gives D|N. Removing factors of two and three removes no factor of D, so
a nonzero core cannot be smaller than D.

There is also an exact unrestricted optimum. From the recurrence,

    gcd(C_i,C_(i+1))=gcd(C_i,D)=g.

A common divisor of adjacent numerators divides D; conversely a divisor
of C_i,D is odd and divides C_(i+1). Bezout supplies integers u,v with
u C_i+v C_(i+1)=g. Reduction modulo two gives u+v odd. Every phase
combination is a multiple of g, and g is prime to six. Hence its nonzero
core is at least g, with equality attained by this Bezout combination.
For K=1, C_0=1 and the same conclusion is immediate.

Thus the normalized optimum is g/D=1/d, where d=D/g is the native
forcing. Arbitrary coefficient freedom detects nonadmission; it does
not show that every nontrivial word is nonordinary. A bounded-support
or bounded-height choice must still be derived from the actual source.

For the retained unit-trinomial counterexample, adjacent phases
3709,3710 admit a Bezout value 1, but the direct Euclidean coefficients
have 24726 bits. This example is not a necessary lower bound: the
[[theory/g0_cycles/L11684_balanced_unit_phase_boundary/_index|centered construction]] has much smaller coefficients and a sharp boundary.

The argument uses one ordinary integer cycle exactly at full D|C_0
and the nonzero-integer lower bound. It is not a claim about a density,
a 2-adic path or a denominator-cleared native orbit. For integer cycles
of 3x-1 or 5x+1, the same consumer with the actual full divisor and its
own unit primes cannot exclude the retained positive cycles.
