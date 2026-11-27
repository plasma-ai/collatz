---
name: theory/g2_divergence/L4556_finite_algebraic_asynchronous_companions
title: "Finite algebraic companions with different clocks"
desc: "Finite literal algebraic companions reduce to rational lines, with exact clock potentials and H2 transport in the nonconstant case."
tags: []
sources: []
id: L4556
statement: |
  Let x_t=T^t(n) tend to infinity and let y_r=T^r(m), where n,m
  are positive integers and T is the shortcut 3x+1 map. Suppose finitely
  many nonzero polynomials in Q[X,Y] vanish along paired cuts t_j,r_j,
  with t_j strictly increasing and r_j nondecreasing and cofinal. Suppose
  the literal input and output blocks between cuts, together with their
  polynomial states, belong to a finite edge set; input blocks are nonempty,
  output blocks may be empty. After deleting a finite prefix and refining
  by irreducible factors, all recurrent curves are rational lines. Either
  all are horizontal and y is bounded, or all have positive slopes and y
  diverges. In the latter case clock and odd-count differences at cuts
  are integer state potentials, and x is H2 if and only if y is H2,
  where H2 means cofinal present-dominated times of bounded odd-run depth.
  The hypotheses do not construct an output source or make m smaller than n.
status: proved
tier: 0
depends_on: ["L4553"]
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:07:55Z
---

# Finite algebraic companions with different clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4556_finite_algebraic_asynchronous_companions/_proof|_proof]]: Exact argument and scope of L4556.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is asserted. The precise statement is in the
frontmatter and its [proof](_proof.md) retains the hypotheses and controls.

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/_index|companion and reset sketch]] explains which
transport link this supplies and why original-source coverage remains open.

**Dependency role.** After the curve classification and synchronization,
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553 supplies H2 transport for the resulting finite positive affine list]].

## How to verify

Read the proof and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/_index|finite evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/main.py
~~~

The written argument proves the universal statement; the executable checks
exact identities, specified finite inputs and the separately scoped controls.
No numerical extrapolation or infinite integer realization is inferred.

## Roadmap

The stated result is complete at author standing. Its use toward L528 still
requires the original-source supplier in the linked sketch.
