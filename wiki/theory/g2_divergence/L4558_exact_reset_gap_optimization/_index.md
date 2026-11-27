---
name: theory/g2_divergence/L4558_exact_reset_gap_optimization
title: "Exact optimization of a finite pole-gap reset"
desc: "A finite arrangement computes every positive-slope reset optimum, retaining exact zero gaps and the full original pair."
tags: []
sources: []
id: L4558
statement: |
  For a finite nonempty list p_i,q_i>0 and c_min>0, put
  delta_i(c)=q_i-c*p_i. The minimum of max_i|delta_i(c)| over
  c>=c_min equals max(M0,max_i(c_min*p_i-q_i)), where
  M0=max_(i,j)(q_i*p_j-q_j*p_i)/(p_i+p_j). Define R(c) as the
  largest absolute gap divided by the smallest nonzero absolute gap,
  with R(c)=1 when all gaps vanish. Its infimum on c>=c_min is the
  minimum of its values at c_min, all q_i/p_i, all
  (q_i-q_j)/(p_i-p_j) with p_i!=p_j, and all
  (q_i+q_j)/(p_i+p_j), discarding candidates below c_min, together
  with the limit max_i(p_i)/min_i(p_i) at infinity. Exact zero gaps
  are omitted only at their own candidate point. For two fixed literal
  shortcut orbits on a finite synchronous window, p_i=(P_y(i)/P_x(i))
  *(x_i+1) and q_i=y_i+1 give exactly all affine certificates obtained
  from one positive initial slope and thereafter transported by branch
  identities. This finite optimization supplies no cofinal source choice.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:07:55Z
---

# Exact optimization of a finite pole-gap reset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4558_exact_reset_gap_optimization/_proof|_proof]]: Exact argument and scope of L4558.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is asserted. The precise statement is in the
frontmatter and its [proof](_proof.md) retains the hypotheses and controls.

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/_index|companion and reset sketch]] explains which
transport link this supplies and why original-source coverage remains open.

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
