---
name: theory/g2_divergence/L4377_residual_level_source_cost
title: Residual-level delay and local source cost
desc: "Exact finite tails and source lattices force time-span costs for nonzero bounded-residual completions; formal pd density does not supply level-relative recurrence."
tags: []
sources: []
id: L4377
statement: |
  On a positive integer shortcut Collatz orbit write z_t=x_t+1,
  alpha_t=3^O(t)/2^t and c_t=E_t/3^O(t) in the exact prefix identity.
  Let integer coefficients at starts t_i in [b,n], B=n-b>=1,
  annihilate the initial quotients u_i=floor(z_(t_i)/3^a) at a common
  nonnegative residual level a. Put H=sum |gamma_i|,
  S=sum gamma_i alpha_(t_i)/3^a, xi_n=z_0+c_n and
  M=max_i[alpha_(t_i)(c_n-c_(t_i))+(z_(t_i) mod 3^a)].
  If S is nonzero, M is positive and
  H>=xi_n alpha_b/(2^B M)>=z_b/[2^B(2^B+3^a-2)].
  With individual initial levels in [0,A], the weaker bound is
  H>=z_b/[3^A 2^B(2^B+3^A-2)]. For columns obtained by fixed
  per-column refinement of canonical levels, aligned clock increase
  Omega at shift m gives source divisibility 3^d, where
  d=O(b)-A+Omega>=0. If that complete source and value J are nonzero,
  their full primitive surplus obeys 2^sigma<=2^(n+m)|J|/3^d.
  Under finite deposits, two clean starts t and t+q at common refinement h
  with equal refined quotient obey q>h log_2 3+log_2 R. If both residual
  levels lie in [0,A], then |O(t+q)-O(t)-q log_3 2|<A+1.
  Formal pd density and finite deposits alone do not ensure such repeats
  at unbounded h: the formal word (110)^infinity has pd density 2/3,
  finite c_infinity=4, smooth limiting phase submeasure, and eventually
  singleton quotient occupancy in each fixed residual band. It has no
  positive ordinary integer realization. None of these statements bounds
  all completions on banks of unrestricted growing span.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4360", "L4361"]
created: 2026-10-27T02:37:52Z
updated: 2026-10-31T20:26:15Z
---

# Residual-level delay and local source cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4377_residual_level_source_cost/_proof|_proof]]: Finite-prefix error identities, integer source spacing, full content and an expanding formal word establish the stated restricted barriers.

***

**Standing.** Author-recorded proof, tier 0, stale. This is a restriction on
specified families, not a proof or refutation of L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4360 and L4361, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) uses
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's canonical clock]] (which L4358's refutation as stated
leaves standing),
[[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361's clean phase convention]],
and [[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_index|L4360's complete content identity]].
The finite local cost bound itself needs neither pd starts nor an infinite
deposit limit.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/refined_completion|The research account gives the variable-refinement repair and exact finite full-image optima]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The stated infinite obstruction follows from the formal calculation, not
from its finite sample. All actual Collatz samples are convergent.

## Roadmap

Banks whose spans grow at least comparably to log z_b escape the useful
range of these bounds. Their original-integer selected-height estimate
remains open.

Lifting the stale mark needs an independent re-verification of the whole
card, with L4358's clauses taken from
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]],
once L4360 and L4361 are re-verified.
