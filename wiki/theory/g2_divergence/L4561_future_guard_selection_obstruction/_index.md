---
name: theory/g2_divergence/L4561_future_guard_selection_obstruction
title: "A future guard defeats every shallow cut inside an excursion"
desc: "A future guard defeats every shallow cut inside an excursion."
tags: []
sources: []
id: L4561
statement: |
  Let U_r,Z_r, r>=2, be L4605's closed P-to-P excursion,
  P(x)=17(x+1)/32-1, of length L, with a common-odd source ramp.
  Replace the five-one terminal input guard by g=floor(2L/3) ones
  and then a power-of-two tail. Arbitrarily large ordinary positive
  realizers n, m=P(n), 0<m<n, exist. At the excursion entrance
  the full input envelope is 15 and its depth is five.
  Every globally pd input cut of depth at most five in offsets
  0<=t<=L satisfies t<=2 and D_y(t)>=18r-3.
  Thus uniform selection inside this single closed excursion fails.
  At q=6r+1 put d=2r-1, X=x_q+1, D=3^(d+1)/2 and
  lambda=(x_L+1)/(3^d*X). Every reset with initial gap -u<=0
  has gaps -u,(1-u)/2,-lambda*(D+u) at q,q+1,L.
  Their nonzero-gap ratio is at least 1/[lambda*(3D+1)],
  sharp at u=1/3 when that bound is at least one.
  The minimal normalized original slope at q is 17/32+3/(2X).
  No fixed-source cofinal or asymptotic gap-ratio claim is asserted.
status: proved
tier: 0
depends_on: ["L4605"]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:06:59Z
---

# A future guard defeats every shallow cut inside an excursion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4561_future_guard_selection_obstruction/_proof|_proof]]: Ordinary all-parameter guard obstruction with exact reset cost.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination, grade or Lean warrant is asserted. The [proof](_proof.md)
retains every hypothesis and limitation; no proof of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605 supplies the closed excursion, its carry formulas and ordinary terminal realization]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/_index|The completion-budget sketch]]
places this result in the whole-target argument and identifies the remaining
one-integer supplier.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/evidence/_index|the exact finite evidence scope]].
The finite tests use integer and rational arithmetic and retain their input
words. They do not establish a cofinal supplier.

## Roadmap

The displayed statement is complete at author standing. Cofinal endpoint
availability on one divergent positive H2 source remains open.
