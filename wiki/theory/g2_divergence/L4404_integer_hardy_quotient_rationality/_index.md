---
name: theory/g2_divergence/L4404_integer_hardy_quotient_rationality
title: Integer polynomial series with a Hardy numerator and denominator
desc: A bilinear filtered-Hankel identity and logarithmic integer-polynomial separation force rationality from two square-integrable Hardy functions.
tags: []
sources: []
id: L4404
statement: |
  Let f_t(u) belong to Z[u] for every t>=0. Suppose measurable circle
  functions h_t(u), g_t(u) satisfy sum_t integral (|h_t|^2+|g_t|^2)<infinity,
  g_t=sum_(j=0)^t h_j*f_(t-j) almost everywhere for every t, and
  integral log|h_0(u)| > -infinity. Circle measure is normalized.
  Then the formal series sum_t f_t(u)*s^t belongs to Q(u)(s).
  In particular, if F=sum_t f_t(u)*s^t is analytic on the bidisk,
  h is nonzero, and h and h*F both belong to H^2 of the bidisk,
  then F belongs to Q(u)(s).
status: proved
tier: 0
lean: Collatz.L4404.claim
depends_on: []
created: 2026-10-26T18:20:00Z
updated: 2026-11-27T17:30:59Z
---

# Integer polynomial series with a Hardy numerator and denominator

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_proof|_proof]]: Nuclear-norm decay makes all sufficiently large integer polynomial Hankel determinants vanish, and a direct recurrence argument gives rationality.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in
the `lean:` field, `Collatz.L4404.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. This is a rationality
criterion, not an estimate producing its numerator and denominator.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/_index|focused
examination of the frozen statement and proof]] on 2026-10-26
returned refutation-failed for the conditional implications.
It carries no grade or tier assertion and does not produce a
multiplier for an actual H2 orbit. This page makes no claim of priority.

The [proof](_proof.md) includes the circle-parameter version: the
coefficients h_t and g_t need not be analytic in u. Its finite log-mean
assumption on h_0 is explicit. In the bidisk case it follows from a
nonzero one-variable Hardy coefficient after removal of an initial
time power.

[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405
uses this criterion to turn a fixed-source quadratic multiplier bound,
or a logarithmic-mass bound, into boundedness of a shortcut orbit]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|multiplier
sketch keeps the missing uniform estimate open]].

**How to verify.** Read the proof, including the algebraic rationality
step. Run the evidence entry point in the linked
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|finite
control record]]. It checks the filtered-Hankel identity and polynomial
determinant factorization exactly, including nonconstant h_0.
Finite checks do not establish the infinite Hardy estimate.

## Roadmap

The stated conditional implication is complete at author standing.
Constructing its two Hardy functions for an actual H2 orbit remains
the open link of the application.
