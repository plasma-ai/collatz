---
name: theory/models_computation/L1002_conditional_height_phase_observation
desc: "A polynomial phase-observation bound on typical fibers of the total geometric height."
tags: []
sources: []
id: L1002
statement: |
  For a positive composition a=(a_1,...,a_m) of h, put
  A_i=a_1+...+a_i and N(a)=sum_(i=1)^m 3^(i-1)2^(h-A_i).
  Let psi_(m,h)(t) be the uniform mean of exp(2*pi*i*t*N(a))
  over all such compositions. For every m=2^j>=8, every integer
  7m/4<=h<=9m/4 and every real t,
  1-|psi_(m,h)(t)|^2 >= |1-exp(4*pi*i*t)|^2/(64*m^6).
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:03:34Z
---

# theory/models_computation/L1002_conditional_height_phase_observation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1002_conditional_height_phase_observation/_proof|_proof]]: Bounded integer coefficients and overlapping composition chains prove the conditional-height observation inequality.

[[theory/models_computation/L1002_conditional_height_phase_observation/evidence/_index|evidence/]]: Exact finite coefficients, composition counts and restart witnesses supporting the analytic conditional-height argument.

***

**Standing: author tier 0.** The infinite inequality has an analytic
[proof](_proof.md). The finite executable checks support its integer
identities and counts; they are not an independent review or a proof of
any global Fourier rate.

## Roadmap

A bounded-coefficient integer identity observes the unit phase along a
chain of compositions with the same total height. Many such chains exist
in every stated fiber. Their overlaps cost at most a factor of $m$,
giving the explicit polynomial constant.

## Scope and use

For independent positive geometric variables with
$\Pr(a_i=a)=2^{-a}$, conditioning on their sum $h$ gives exactly the
uniform law in the statement. At an odd modulus $q$, the inequality
observes the phase $\eta 2^{-(h-1)}$ without losing a factor of three
from its conductor. Here negative powers of two denote modular inverses.

The averaging is over the **whole composition fiber**. It is not a bound
for each orbit of a fixed permutation group. The
[[research/models_computation/height_preserving_phases/_index|conditional-height
kernel]] gives the exact application and its unproved global probability
estimate. It also records why Jensen's inequality cannot transfer this
loss estimate to the smaller tree orbits.

These are distributional statements about finite positive words, not a
selection of the word of one positive integer. Changing the additive
sign conjugates the characters. The local proof also works with five
in place of three, as detailed in the proof. Thus it supplies no
individual-orbit convergence conclusion.

## Verification

    uv run --no-sync python wiki/theory/models_computation/L1002_conditional_height_phase_observation/evidence/main.py

Both modes run all declared fixtures: bounded integer coefficients,
composition-chain identities, exact good-base counts, and common-frequency
restart examples. Complex means are explicitly labeled diagnostics.
The [evidence description](evidence/_index.md) separates these scopes.
