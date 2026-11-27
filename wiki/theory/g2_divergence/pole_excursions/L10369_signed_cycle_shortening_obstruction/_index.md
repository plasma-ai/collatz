---
name: theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction
title: "Signed cycle words exclude every profitable equal-count shortening"
desc: "An all-endpoint obstruction for the two native signed-cycle words, proved by weighted ancestor bounds and a finite entry table."
tags: []
sources: []
id: L10369
statement: |
  Let w be either (110)^infinity or (11110111000)^infinity, beginning
  at the positive 3x-1 cycle minimum 5 or 17 respectively. Let A_t
  count its ones before t and P_t=3^A_t/2^t. For any 0<=s<u, write
  W=w[s,u), a=O(W), and L=u-s. If a word V has a ones, length L-D
  with D>=1, and 3^a divides 2^D*C_V-C_W, then 2^D<=P_s.
  Here C_U=sum_k 3^(O(U)-1-k)*2^i_k, with i_k the positions of
  its ones. Thus no positive 3x+1 realization of a finite prefix
  of either word has a strict equal-count gap trade, at any cut
  and endpoint contained in that prefix, with complete price
  P_s/2^D<1. These are word obstructions, not divergent positive
  3x+1 realizations.
status: proved
tier: 0
depends_on: [L8407]
created: 2026-10-28T11:00:00Z
updated: 2026-10-28T11:11:22Z
---

# Signed cycle words exclude every profitable equal-count shortening

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction/_proof|_proof]]: Weighted positive ancestors, a first-entry reduction, and the complete original price.

***

**Standing.** Author-recorded proof, tier 0. The infinite words are realized
by negative cycles for $3x+1$ and by positive cycles for $3x-1$.
No divergent positive $3x+1$ source is constructed or excluded.

**Argument.** [The proof](_proof.md) bounds every positive signed ancestor,
then applies the exact same-count word guard. The bound for the cycle of
$17$ needs only the actual trajectories from $1$ through $31$.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting/_index|L8407 supplies the integral inverse-word criterion and complete original price]].
The signed weighted bounds are proved directly.

## How to verify

Read the proof and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/_index|the exact finite entry, word, and control checks]].
The first-entry inequality carries the unrestricted ancestor and endpoint
quantifiers; a bounded inverse-tree search is not their warrant.

## Roadmap

The stated obstruction is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/_index|The source-acquisition sketch retains the fixed positive original as its open input]].
