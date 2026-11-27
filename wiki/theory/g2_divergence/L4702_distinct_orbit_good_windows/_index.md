---
name: theory/g2_divergence/L4702_distinct_orbit_good_windows
title: Polynomial source normalization and geometric good windows
desc: Distinct positive ternary orbit states bound the normalized additive term by growth of order L^(1/9), giving a quantitative density of windows with small relative increment.
tags: []
sources: []
id: L4702
statement: >-
  Let x_t be one positive integer shortcut 3x+1 trajectory with source n,
  let o_L count its odd states at times t<L, and put
  P_L=3^o_L/2^L and S_L=x_L/P_L-n. On every finite prefix whose states
  are distinct, 1+S_L<=n+S_L<=3 n max(1,o_L)^(1/9)
  <=3 n max(1,L)^(1/9). If the entire trajectory has distinct states,
  fix an integer ell>=1, beta>1, an integer r_0>=1, and
  r_(j+1)=ceil(beta r_j). For every R>1, the indices j>=1 with
  (1+S_(ell*r_j))/(1+S_(ell*r_(j-1)))>=R have upper asymptotic
  density at most log(beta)/(9 log(R)). In particular a divergent
  positive integer trajectory satisfies these conclusions.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Polynomial source normalization and geometric good windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_proof|_proof]]: A harmonic bound on odd states prime to three yields exponent one ninth; a telescoping product bounds the density of large window increments.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) uses the arithmetic packing of distinct odd
states. No real convergence or strict odd-density gap is assumed.

**Scope.** Density is on the specified geometric sequence of windows.
It is not a density of present-dominated events or a statement about
every window. H2 is not a hypothesis of this claim.

**Area frame.** The
[[theory/g2_divergence/_index|g2 divergence chapter]]
places this estimate in the actual-source divergence problem.
In the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone|finite-cone construction]]
it can support the weaker absolute-value certificate when a separately
supplied sequence of useful forms meets these windows.

**How to verify.** The proof is the finite product identity and a harmonic
sum bound, followed by telescoping logarithms. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact source controls]]
also check the polynomial inequality on specified distinct prefixes,
without inferring the infinite assertion by exhaustion.

## Roadmap

The estimate is established at author standing. A cofinal supply of
forms need not meet a positive-density set of windows. Synchronization,
or a supply directly inside the full sign cone, remains an additional
open requirement.
