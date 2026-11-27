---
name: theory/g1_tower/L3203_adjacent_paired_monotonicity
desc: A shallow-burst formal H1 word has decreasing optimal paired gain at consecutive normal cuts.
tags: []
sources: []
id: L3203
statement: |
  For every formal shortcut parity word whose depths tend to infinity
  along present-dominated times, define its carry series by
  c_j=2^{E_j}-2^{E_{j-1}}, E_{-1}=0, where E_j counts even
  letters before odd letter j. At each normal cut N=2n let h_n
  be the complete original-x coefficient norm, H_n=2n+E_{2n}+1,
  and rho_n=-1-sum_{j<=2n}c_j(2/3)^j modulo 2^{H_n}.
  Let G_pair(n) be 2^{H_n} divided by the minimum of
  max(h_n(z),h_n(v)) over independent primitive odd-slope
  integer pairs z,v satisfying a rho_n+b=0 modulo 2^{H_n}.
  Whenever both N=2n and N+2 are normal, G_pair(n+1)>=G_pair(n).
status: refuted
tier: 0
depends_on: [L3200, L3202]
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:17:24Z
---

# theory/g1_tower/L3203_adjacent_paired_monotonicity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3203_adjacent_paired_monotonicity/_refutation|_refutation]]: The complete paired minima at normal orders 88 and 90 decrease on an explicit burst word with tending pd depth.

***

**Standing.** Author-recorded refutation, tier 0. The
[counterexample](_refutation.md) concerns formal-word H1 and two
specified finite cuts. It refutes neither L527 nor a cofinal block estimate.

**Dependency roles.**
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 identifies the complete norm at both cuts]].
[[theory/g1_tower/L3202_source_norm_block_transport/_index|L3202 relates the decrease to every admissible nonexpansive chart]].

## How to verify

Run the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/_index|exact evidence]], which reconstructs the
burst, both complete minima, full content and source horizons.

## Roadmap

The one-step premise is refuted. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/_index|block replacement]]
has successful finite tests but no all-H1 contraction theorem.
