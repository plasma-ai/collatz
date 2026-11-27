---
name: theory/g2_divergence/L4519_paired_single_tape_rigidity
title: "Rational leading ratios on one word-complete paired tape"
desc: "Two positive integer paired chains with a rational leading ratio share an endpoint when the input tape contains every finite binary word."
tags: []
sources: []
id: L4519
statement: |
  Let v_j,w_j be positive ordinary integers, for all j>=0, satisfying
  128v_(j+1)=243v_j-9+e_j and 128w_(j+1)=243w_j-9+delta_j,
  with e_j,delta_j in {0,1}. Put r=243/128 and
  c(v)=lim_(j->infinity)r^(-j)v_j, and similarly c(w).
  These limits exist and are positive. If the input tape e contains
  every finite binary word and lambda=c(w)/c(v) is rational, then
  w_a=v_b for some nonnegative a,b, and lambda=r^(b-a).
  No rule for selecting the output tape is assumed. The conclusion
  does not classify irrational leading ratios or growing families of filters.
status: proved
tier: 0
depends_on: [L4516]
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:31:01Z
---

# Rational leading ratios on one word-complete paired tape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4519_paired_single_tape_rigidity/_proof|_proof]]: An integral bounded correction gives a deterministic finite machine, whose complete component supplies a full cylinder for prefix rigidity.

***

**Standing.** Author-recorded proof, tier 0; no independent review is asserted.

The finite-state reduction in the [proof](_proof.md) turns one actual
integer chain into a full continuation cylinder. Only at that point does
it use [[theory/g2_divergence/L4516_paired_affine_prefix_substitution/_index|L4516's classification of full-cylinder paired affine maps]].
A word-complete tape means one containing every finite binary word, not
a probabilistic or density assumption about ordinary Collatz inputs.

## How to verify

Read the proof, including its integer correction bound and the complete
component lemma. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence checks the guarded prefix controls]];
finite examples do not prove the theorem's universal quantifiers.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/finite_transport|transport analysis]]
distinguishes this restriction on paired leading ratios from finite
affine transport on raw shortcut orbits. Neither supplies the ordinary
source required by the whole L528 descent sketch.
