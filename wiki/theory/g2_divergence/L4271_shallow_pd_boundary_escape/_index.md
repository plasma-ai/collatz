---
name: theory/g2_divergence/L4271_shallow_pd_boundary_escape
title: Shallow pd starts do not give uniform boundary compactness
desc: Complete positive Collatz orbits from (4^j-1)/3 have depth-one pd starts and orbit functions that vanish inside the value disk while their parity traces do not.
tags: []
sources: []
id: L4271
statement: |
  For shortcut 3x+1 let n_j=(4^j-1)/3, j>=1, and
  F_j(s,u)=sum_(t>=0) s^t u^(T^t(n_j)).
  Each n_j is present-dominated with depth v2(n_j+1)=1, and every
  orbit reaches the 1,2 cycle. On compact subsets of the open bidisk
  F_j tends uniformly to zero. On the value boundary u=-1,
  F_j(s,-1)=1/(1-s)-2-2*s^(2j)/(1-s^2), which tends locally uniformly
  on |s|<1 to 1/(1-s)-2. Hence taking this parity trace is not continuous
  for compact convergence on the bidisk, even on complete positive
  Collatz orbits started at depth-one pd points.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T07:10:52Z
updated: 2026-10-26T07:10:52Z
---

# Shallow pd starts do not give uniform boundary compactness

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4271_shallow_pd_boundary_escape/_proof|_proof]]: Complete orbit formulas, exact depth bounds, and the noncommuting boundary trace.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed.

**Area frame.** [[theory/g2_divergence/_index|The divergence area separates
ordinary integer histories from limits of histories with changing seeds]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|The
orbit-resolvent repair uses this family to reject a boundary compactness step]].
It does not refute the fixed-seed trace estimate proposed there.

**How to verify.** Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence/_index|shared
evidence checks complete histories for j=1,...,24 and exact trace values
for j=1,...,7]].

## Roadmap

The boundary discontinuity is complete at author standing. It concerns
compactness in the value variable; it supplies no counterexample to a
mixed time-arc bound for one fixed seed.
