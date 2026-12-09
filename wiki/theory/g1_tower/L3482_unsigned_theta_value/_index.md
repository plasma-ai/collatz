---
name: theory/g1_tower/L3482_unsigned_theta_value
title: A negative-rational exclusion for the unsigned theta phases
desc: |
  Explicit unbalanced q-Pade polynomials exclude nonpositive rational
  2-adic values of each unsigned theta phase at q=2/3. The exact
  leading comparison is 2^21>3^13. The result does not exclude an
  integer value of the signed four-phase combination K.
tags: []
sources: []
id: L3482
statement: |
  Put q=2/3. For e in {5,11,17,23}, let
  Q_e=sum_(n>=0)16^n*q^(12*n^2+e*n), convergent in Q_2.
  Then Q_e is not a nonpositive rational number, where rational
  nonpositivity refers to its usual ordering in R. This does not
  identify the Q_2 value with the positive real value of the series.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# A negative-rational exclusion for the unsigned theta phases

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3482_unsigned_theta_value/_proof|_proof]]: Gaussian polynomials give a cancellation window, exact dyadic order,
bounded positive real evaluations, and a quadratic precision surplus.

[[theory/g1_tower/L3482_unsigned_theta_value/evidence/_index|evidence/]]: Reconstruct the Gaussian auxiliaries and independently check their
cancellation window, degree, real signs, dyadic residual order and
primitive content for the four phases and multiplier-five control.

***

The [proof](_proof.md) constructs the auxiliaries explicitly. Standing is
author-recorded, tier 0. It uses no external value theorem, independent review,
or Lean proof.

The statement is directional: it does not claim irrationality, and it does not
exclude positive rational 2-adic values. The sign of the real evaluations of
the auxiliary polynomials supplies nonvanishing at a hypothetical nonpositive
rational value. The real infinite series is never identified with its 2-adic
value.

These are the unsigned states in the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/theta_continuation|four-phase formula for K]].
Separate negative-value exclusions for the Q_e do not exclude a negative
rational linear combination of them, and give no such statement for the
signed Psi states. Thus neither the strict Thue-Morse calibration nor L527
follows from this result. The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|phase auxiliary note]]
states the failed extensions precisely.

For the multiplier-five test q=2/5, the leading comparison would require
2^21>5^13, which is false. For the negative-offset Collatz identity the
corresponding series value has the opposite sign, outside this theorem's
excluded range. No cyclic integer bank is excluded.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3482_unsigned_theta_value/evidence/main.py
```

The checker reconstructs the polynomials, checks their exact cancellation
window and first surviving coefficient, and verifies their cleared evaluations,
primitive content, and exact dyadic residual order. The infinite conclusion
uses the proof, not extrapolation of the finite checks.

## Roadmap

The stated directional nonpositive rational exclusion for unsigned theta phases is closed at author standing (tier 0; no independent review or Lean formalization). Extending exclusions to signed four-phase combinations and the strict Thue-Morse calibration in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|the phase-auxiliary analysis]] remains open.
