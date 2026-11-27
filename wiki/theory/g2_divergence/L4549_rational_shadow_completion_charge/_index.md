---
name: theory/g2_divergence/L4549_rational_shadow_completion_charge
title: "Rational-shadow completion has an exact original charge"
desc: "Ternary denominator correction produces a literal positive predecessor; its smooth-core price and clock merger condition remain separate."
tags: []
sources: []
id: L4549
statement: |
  For odd n>=3 put h=(n-1)/2, x_t=T^t(n), y_t=T^t(h),
  and x_t+1=A_t(y_t+1)+C_t with A_t=2*3^k, where k is the
  difference of odd-step counts through t. Suppose y_t is odd,
  D=v2(y_t+1), and xi=C_t-1<0 has reduced denominator 3^j.
  If the rational shadow xi reaches -1 in r=s+e<=D+1 steps,
  r>=1, with s odd branches and e even branches, then s>=j and
  z+1=3^j(x_t-xi)/2^(e+j) defines a positive ordinary integer
  satisfying T^(s-j)(z)=x_(t+r). Its smooth order is
  Psi(z)=Psi(x_(t+r))=(phi(y_t),v2(y_t+1)+v3(y_t+1)+1+k-e).
  Also y_(t+r-1)+1=3^(e-k-1)(x_(t+r)+1); exponent zero
  gives a merger of the original h and n. Payment of z at the
  original order is not implied by completion and the observed
  forward floor: n=5896667131 has a completion at t=29,r=3
  with z=4787092792 unpaid, no merger, and Psi(T^i n)>=Psi(n)
  for every 0<=i<=32. This input reaches 1, has complete initial
  depth envelope 6, and first violates the forward floor at i=33.
status: proved
tier: 0
depends_on: [L4547]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:25:00Z
---

# Rational-shadow completion has an exact original charge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4549_rational_shadow_completion_charge/_proof|_proof]]: Ternary denominator payment, literal odd ancestors, the exact smooth price and its finite counterexample.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent review,
formal verification or whole-target solution is asserted.

**Dependency roles.** [[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_index|L4547]] converts the computed smooth order to an actual ancestor order.

The counterexample is a convergent ordinary orbit, not a divergent H2
minimum. It refutes the local implication stated here and leaves a supplier
using the entire grand orbit and complete H2 hypothesis open.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/_index|original-source evidence]] reconstructs the finite witnesses and literal controls;
quantified conclusions rest on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/_index|original-ancestor construction]] identifies what this result supplies
and the remaining whole-target coverage gap. L528 remains open.
