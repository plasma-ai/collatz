---
name: theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects
desc: Nonresonant particular Fourier weights have explicit zero intervals and a fixed-degree
  necessary arithmetic support condition.
tags: []
sources: []
id: L3051
statement: 'For a in {3,5}, p>=5 prime not dividing a, q=a/2 in F_p,

  m=ord_p(q)>=4 with gcd(m,3)=1, H=3m, epsilon=(-1)^(m+1), and

  2^H!=epsilon mod p, let 2^j b_j be the particular solution of the

  three-phase recurrence with b_j H-periodic, in the common moments conventions.

  For every d>=1 and eta in {1,-1}, the number z_p of zero Fourier

  coefficients of b_j is given by the source-interval formulas (N)-(I2)

  in the proof and is independent of d and eta. For a=3, if z_p>0 then

  p divides gcd(3^m-2^m,F(epsilon 2^m)), where F is the explicit degree-36

  integer polynomial J_0 J_1 J_2 Q_3(x) Q_3(x^2) in the proof.

  For every n>=1, v_p(content_X W_n(a/2,X))>=max(0,n-6m+z_p).

  [zero-order particular modes only; no higher-jet support or orbit exclusion]'
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects

[[theory/g1_tower/three_phase_arithmetic/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_proof|_proof]]: Three cyclic Fourier recurrences give the zero intervals and polynomial support condition.

[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/evidence/_index|evidence/]]: Executable exact finite checks supporting L3051, with coverage and limitations stated in the driver.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) solves
the three multiplicative Fourier orbits, with two interior sources on each.
Its interval tests are exact. Norm-taking gives only a necessary polynomial
support condition. The hypotheses exclude m divisible by 3 and m<4.

The [evidence](evidence/_index.md) compares the formulas with direct
Fourier-polynomial gcds for 154 prime/multiplier pairs at d=1,2,3.
The statement's infinite scope rests on the algebraic proof.

The support conclusion does not cover every arithmetic surplus prime:
[[theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_index|L3052 gives a first-confluent finite-minor defect with no missing zero-order mode]].
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus|The arithmetic-surplus sketch states the remaining cofinal gap]].

## Roadmap

The stated classification and divisor are closed at author standing.
Higher jets and their weighted accumulation over changing primes remain open.
