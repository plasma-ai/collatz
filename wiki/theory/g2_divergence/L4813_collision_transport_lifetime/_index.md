---
name: theory/g2_divergence/L4813_collision_transport_lifetime
title: "Nonzero collision transport has a finite dyadic lifetime"
desc: "Positive integer branch algebra bounds the lifetime of a transported nonzero lag collision; its normalized displacement gain does not imply Gram-norm contraction."
tags: []
sources: []
id: L4813
statement: |
  Let a>=3 be odd, c in {-1,1}, and T(x)=x/2 for even positive x and
  (a*x+c)/2 for odd positive x. For distinct integers x,y and nonzero integer
  delta with x,y,x+delta,y+delta all positive,
  T(x+delta)-T(x)=T(y+delta)-T(y) if and only if delta is even and x,y
  have the same parity. Consequently a nonzero equal-difference collision
  at distinct starts can persist for at most v2(abs(delta))+1 consecutive
  times under simultaneous iteration. At a persisting step its difference
  changes by a^e/2, with e the common starting parity. On doubling a
  spatial normalization Q, its normalized magnitude changes by a^e/4.
  This does not yield strict contraction of the original Gram norm:
  on the ordinary source 27, N=80,r=3,V=2, the columns (8,-4) and (8,-6),
  eligible in the support of L4807, both have squared norm 9/4 for weight
  1+4^(-r)|F_N|^2, although their normalized displacement ratio is 3/4.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# Nonzero collision transport has a finite dyadic lifetime

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4813_collision_transport_lifetime/_proof|_proof]]: Author proof of L4813: Positive integer branch algebra bounds the lifetime of a transported nonzero lag collision; its normalized displacement gain does not imply Gram-norm contraction.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

The [proof](_proof.md) gives the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|shared exact evidence]] reconstructs the finite witnesses and controls; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The transport law and its stated norm counterexample are proved. A useful ternary estimate must control the complete signed Schur gain, including newly born collisions and both endpoints; displacement contraction alone does not do so.
