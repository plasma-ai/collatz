---
name: theory/g2_divergence/L4510_residue_clock_source_obstruction
title: "Arbitrary clocks on the nonzero modulo-nineteen profile graph"
desc: "Variable slopes and unrestricted edge words still give only the original source in a specified full arithmetic-state model."
tags: []
sources: []
id: L4510
statement: |
  Put D={2,5}, S=D x {1,...,18}, c_d=2^(d-2)-3^(d-2), and
  sigma_d(r,u)=(d,13u mod19). At every s=(r,u) choose integers
  p_s,B_s with 0<p_s<=608, p_s*u+B_s=0 mod19, and
  p_s+8B_s+152=0 mod3^(r-2). Set a_s=p_s/19, b_s=B_s/19.
  Suppose each edge s -> t=sigma_d(s) has a finite binary word w,
  possibly empty, of length L, weight A and ordinary ternary carry C,
  satisfying a_t*3^d/2^(d+1)=a_s*3^A/2^L and
  a_t*c_d/2^(d+1)+b_t=(3^A*b_s+C)/2^L.
  Then every a_s=32 and b_s=-5. Every depth-two edge word is 110;
  every depth-five edge word is 110111. In particular there is no
  solution with all a_s<32. There is no imposed offset or word-length
  bound. At the first normalized anchor of a depth-{2,5} source n,
  the r-2 odd predecessors paid by the stated guard return exactly n.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:26:00Z
updated: 2026-12-09T08:08:24Z
---

# Arbitrary clocks on the nonzero modulo-nineteen profile graph

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4510_residue_clock_source_obstruction/_proof|_proof]]: Cycle totals give a finite offset interval; exact literal predecessor and multiplier equations complete the classification.

***

**Standing.** Author-recorded proof, tier 0. The theorem-critical finite
computations use integer arithmetic and enumerate their entire derived
domains. There is no independent examination or Lean warrant.

The state records the preceding depth and the nonzero residue of the
normalized integer v modulo 19. Every state admits both next depths.
Unlike a common-slope, matching-count test, this statement permits a
different positive slope at every state and every finite output clock.
The slope bound is the original-source requirement a<=32; an independent
offset bound is not assumed.

The theorem does not classify maps with more history or future information,
dyadic coefficient denominators, additional internal state, an unbounded
set of maps, or a source-dependent restriction of the input language.
It also does not require later states of a general adaptive construction
to satisfy this theorem's original-prefix guard. Paying that guard only
once is a different model, tested in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_arithmetic|adaptive arithmetic construction]].

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared exact evidence]].
It recomputes the entire periodic-offset interval and both finite carry
graphs. The zero residue has an explicit contracting control outside this
theorem's domain. No conclusion about an infinite positive integer input
is inferred merely from a formal state graph.

## Roadmap

The stated arithmetic-state obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Testing adaptive models with richer history, dyadic denominators, or one-time prefix guards in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_arithmetic|the adaptive arithmetic construction]] remains open.
