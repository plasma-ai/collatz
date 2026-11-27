---
name: theory/g2_divergence/L4564_inverse_depth_density
title: "A contracting density weight for high-depth inverse words"
desc: "An exact rational potential bounds the ternary density of high-depth inverse words exponentially."
tags: []
sources: []
id: L4564
statement: |
  For T(x)=(3x+1)/2 on odd x and x/2 on even x, put
  d(x)=v2(x+1) and D(x)=max_(s>=0)(3*d(T^s(x))-2*s).
  Put a=6/5, f(d)=(1+(3/2)^d)/2, Phi(D,d)=a^D*f(d),
  and rho=425/432. Start the formal inverse depth recurrence at (18,6).
  Its even child is (max(0,D-2),0); its odd child is
  (max(3d+3,D-2),d+1). Delete children with D<=15.
  At every integral D>15, D>=3d, d>=0, the even child potential
  plus one third of the odd child potential is at most rho*Phi(D,d),
  with deleted terms omitted. The sum A_N of 3^(-O(w)) over surviving
  words of length N is at most (7137/800)*rho^N.
  For roots u=64q-1 each full word with O odd inverse steps has exactly
  one integer guard class q modulo 3^O. The set admitting arbitrarily
  long surviving guarded words has ternary Haar measure zero and upper
  natural density zero among odd positive q. The formal guard tree is
  finite for ternary-Haar almost every q. This applies in particular
  to actual boundary roots D(u)=18,D(Tu)=15.
  For integer V>=5 and threshold 3V, start at (3V+3,V+1);
  the same rho works with prefactor a^2*f(V+1).
status: proved
tier: 0
depends_on: ["L4506"]
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:47:58Z
---

# A contracting density weight for high-depth inverse words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4564_inverse_depth_density/_proof|_proof]]: Complete author-recorded argument with exact hypotheses and remaining scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes the displayed statement at this standing.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies the finite full-envelope convention]]; the inverse recurrence and congruence-density calculation are derived in the proof.

**Role and limits.** The one-third factor averages root congruences. It is not a pointwise weight on a specified integer, and it creates no future exit.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/_index|The staggered-exit sketch]] places the result at its
exact link in the whole-target argument. It does not claim a solution of L528.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|the exact evidence scope]].
The evidence entry point checks finite instances and explicit inequalities;
the infinite conclusions use the written reductions.

## Roadmap

The displayed statement is complete at author standing. Cofinal ordinary
source availability and actual future shallow-depth exits remain open.
