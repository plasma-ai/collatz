---
name: theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy
title: Unbounded lattice anisotropy at actual shallow pd returns
desc: |
  A family of convergent positive orbits with global depth two refutes a depth-only shape bound while retaining its useful full-content form.
tags: []
sources: []
id: L4307
statement: |
  For every positive multiple m of four, let a=9^m, b=8^m and choose
  k>=3m+2 with k=2 mod 4 and 2^k=-5 mod 3^(2m).
  Then z_0=b*(2^k+5)/a-4 is an ordinary positive integer shifted seed.
  Its actual orbit has prefix (110)^m, reaches 2^k+1 at u=3m,
  then follows k zeros to the 2,3 cycle. Its global depth is at most
  two, and 0,1,u are present-dominated cuts of depths 2,1,0 whose
  values agree modulo five. For this triple the q=5 projection of
  L4306 has basis (b/2,0), ((a-b)/5,4(a-b)/5).
  For m>=8 its Euclidean successive-minima ratio is at least
  (8/5)*((9/8)^m-1), hence is unbounded. The same lower bound holds
  for the l1 minima. Nevertheless the complete local content of
  (110)^m is a-b, giving primitive form z+4 of exact precision 3m
  and height five. The sources vary and all these orbits converge;
  no fixed-source or divergence-only shape estimate is refuted.
status: proved
tier: 0
depends_on: [L4306]
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T15:10:20Z
---

# Unbounded lattice anisotropy at actual shallow pd returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy/_proof|_proof]]: Complete author argument for L4307, with its scope and controls.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
whole-statement review or Lean warrant is retained. This does not prove L528.


**Dependency role.** [[theory/g2_divergence/L4306_three_return_phase_elimination/_index|L4306]]
identifies the projected lattice and its exact normalization. The explicit
family shows why shallow pd information alone cannot control its shape.


The [proof](_proof.md) states the conventions and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared finite evidence]] checks
the declared exact fixtures and controls. The infinite conclusion rests on
the written argument, not on an extrapolation from those checks.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The whole-target sketch]] retains the unresolved
same-integer occurrence and nonzero-height obligation.
