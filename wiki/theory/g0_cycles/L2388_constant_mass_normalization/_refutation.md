---
name: theory/g0_cycles/L2388_constant_mass_normalization/_refutation
desc: "An integral trace of constant odd mass need not normalize to an integral target. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2388_constant_mass_normalization/_refutation

***

Take w=(1,1,2,1,1,4,1,1,3), totals (9,15). The full determinant is
13085=5*2617, the reduced source denominator is 2617, and its minimum is
7999/2617>3. All nine source phases are distinct.

At each of the three trace ticks the weights are (2,1,2), so the constant
mass is c=5. The traces are (19,31,49), with exponent word (1,1,3).
Their normalized phases are (19,31,49)/5, a literal rational unit-forcing
cycle, not an integer one. Thus every premise of the statement holds and
its conclusion fails.

In general a constant-mass normalized trace satisfies the unit-forcing
recurrence and has denominator dividing D=2^a-3^t. Integral unnormalized
trace also makes that denominator divide c. Hence the valid bound is
that the denominator divides gcd(c,D). Here c=D=5, and the bound is
attained. The source's other conductor component remains nonintegral;
its trace integrality is not full source integrality.
