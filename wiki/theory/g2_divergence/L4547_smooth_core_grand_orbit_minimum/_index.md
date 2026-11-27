---
name: theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum
title: "Smooth-core normalization preserves the grand-orbit minimum"
desc: "A literal all-odd predecessor removes ternary factors from x+1 and identifies the full smooth-core floor with the original odd-part/depth minimum."
tags: []
sources: []
id: L4547
statement: |
  For a positive integer y write y+1=2^a 3^b w with gcd(w,6)=1,
  and define Psi(y)=(w,a+b). Then z=2^(a+b)w-1 is a positive
  integer of order (u(z),d(z))=Psi(y), and T^b(z)=y along b odd
  steps. For every nonempty positive grand orbit G, the lexicographic
  minima of (u,d) and Psi on G coincide. At a minimizing n, 3 does
  not divide n+1, and every y in G satisfies Psi(y)>=(u(n),d(n)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:25:00Z
---

# Smooth-core normalization preserves the grand-orbit minimum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_proof|_proof]]: An all-odd ordinary ancestor realizes every smooth-core order.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent review,
formal verification or whole-target solution is asserted.

The proof constructs the ordinary predecessor; it does not supply a point
violating the minimum. The same normalization applies to any nonempty set
closed under positive ancestors, including a union of positive grand orbits.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/_index|original-source evidence]] reconstructs the finite witnesses and literal controls;
quantified conclusions rest on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/_index|original-ancestor construction]] identifies what this result supplies
and the remaining whole-target coverage gap. L528 remains open.
