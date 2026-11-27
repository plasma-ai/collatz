---
name: theory/g2_divergence/L4400_localized_original_source_bound
title: A localized bound for returns to the original source
desc: Smooth time localization bounds the original-source term in the dyadic quadratic transfer identity uniformly in both time radius and dyadic resolution.
tags: []
sources: []
id: L4400
statement: |
  Let a >= 3 be odd, c in {-1,1}, and x_h=T^h(n) be the positive
  integer shortcut orbit with T(x)=x/2 for even x and (a*x+c)/2 for
  odd x. Assume x_h != n for every h >= 1. For a real smooth function
  eta on the circle put eta_hat(h)=integral eta(theta)*exp(-i*h*theta)
  dtheta/(2*pi), and U_q(s)=sum_(t>=0) s^t times the indicator that
  x_(t+1)=n modulo 2^q. For every integer M >= 1 and 0 < rho < 1,
  the absolute value of
  2*Re sum_(q=1)^M rho^(2*(q-1))*integral
  eta(theta)*rho*exp(i*theta)*U_q(rho*exp(i*theta)) dtheta/(2*pi)
  is at most
  2*sum_(h>=1) |eta_hat(h)|*[1+log_2(n+1)+h*log_2(a/2)].
  This finite bound also holds with M=infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# A localized bound for returns to the original source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4400_localized_original_source_bound/_proof|_proof]]: An exact dyadic balance, its terminal term, and a summable Fourier bound for nonreturn to the original source.

[[theory/g2_divergence/L4400_localized_original_source_bound/evidence/_index|evidence/]]: Rational quadratic transfer and source balances, complete control cycles, and integer valuation-height checks; the infinite localization estimate is analytic.

***

**Standing.** Author-recorded proof, tier 0. The bound concerns one term
of a quadratic identity; it does not establish a parity trace bound or
L528. No independent examination or formal verification is claimed.

The [proof](_proof.md) keeps the original integer n in every congruence.
The key estimate is that a nonzero integer difference x_h-n cannot be
divisible by more powers of two than its ordinary height permits.
Smooth time localization pays that height cost. There is no H2 hypothesis.

**Area frame.** [[theory/g2_divergence/_index|The divergence area separates
pointwise estimates from the exclusion of a divergent orbit]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|localized
transfer sketch uses this bound to isolate its remaining signed mixed
term]]. The analytic consumer is
[[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_index|L4270's local
trace criterion]], cited as context rather than a premise of this bound.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4400_localized_original_source_bound/evidence/main.py`.
The finite evidence checks exact transfer balances and height bounds on
positive ternary, signed ternary, and specified quinary controls. The
infinite estimate follows from the proof, not from the tested histories.

## Roadmap

The source bound is complete at author standing. The mixed quadratic
cancellation needed for the trace estimate remains open in the linked
research sketch.
