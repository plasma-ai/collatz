---
name: theory/g0_cycles/L1066_alternating_binary_prefix_crossing
desc: "A sign-crossing residual excludes two alternating copies with arbitrary binary interior prefix carries."
tags: []
sources: []
id: L1066
statement: |
  Let v=(v_0,...,v_(t-1)) be a positive exponent word, t>=1,
  a=sum(v), and 2^a>3^t. For b in {0,1}, let d_b(i) in {0,1}
  for 0<=i<=t, with d_b(0)=d_b(t)=0. Define a word of length
  2t by e_(bt+i)=v_i+d_b(i+1)-d_b(i)+(1-2b)*[i=t-1],
  and assume every e_j>=1. Put Delta=2^(2a)-3^(2t) and let
  x_j=rho_j/Delta be its rational odd-step rotation values. There
  exist 0<=i<t and h in {1,2} such that
  R=x_i-2^h*x_(t+i) satisfies 0<3R<2^h-1. Its numerator over
  the full conductor Delta is odd. Consequently 0<R<1, and the
  word does not give a positive integer cycle. The conclusion is
  uniform in t, the base v, and the number and positions of its
  binary prefix carries.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:35:42Z
updated: 2026-10-24T19:35:42Z
---

# theory/g0_cycles/L1066_alternating_binary_prefix_crossing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_proof|_proof]]: An exact antiperiodic comparison, exclusion of zero differences, and a constructive small odd residual at a sign crossing.

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence/_index|evidence/]]: Exact literal-word, crossing-residual and control checks for alternating binary prefix carries.

***

The [proof](_proof.md) compares the two copies along their actual
trajectories. Their scaled difference reverses sign after one copy.
A zero would force a period incompatible with the two exponent totals.
At a sign crossing, the recurrence supplies a strict small residual.
No norm estimate, logarithm bound or factor of the conductor is used.

This closes the alternating two-type exception left by
[[theory/g0_cycles/L1061_bounded_forcing_carry_residual/_index|L1061's
variable-forcing period reduction]]. A single raised prefix in each
copy is a special case; here each copy may have arbitrarily many raised
prefixes. L1061 is contextual, not a premise of this proof.

**Standing.** Author-recorded proof, tier 0. This family has even length
and even total exponent and does not cover arbitrary cycle words.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence/main.py`.
The exact tests check literal realizations, all comparison recurrences,
the selected full-conductor residual, nonmechanical bases and the integer
controls. They supplement the uniform proof.

## Roadmap

The stated family exclusion has no remaining proof obligation. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|full
cycle-exclusion sketch]] still lacks a construction covering arbitrary
words, including coprime totals.
