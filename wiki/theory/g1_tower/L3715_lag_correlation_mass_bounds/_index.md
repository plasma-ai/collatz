---
name: theory/g1_tower/L3715_lag_correlation_mass_bounds
desc: Repeated lag differences give a necessary energy budget; complete odd-run returns have bounded multiplicity, while large counts alone do not suffice.
tags: []
sources: []
id: L3715
statement: |
  For integer z_0,...,z_{N-1}, N>=1, put F=sum_{t<N}s^t*u^z_t,
  c_p(d)=#{t<N-p:z_{t+p}-z_t=d}, and X=sum_{p>0,d}c_p(d)(c_p(d)-1).
  Then integral |F|^4=2N^2-N+2X. Every time-Hardy multiplier h of finite
  complete energy with integral log|h_0(u)|>=0 satisfies
  log E(h)>=N^2*I(N)/(2N^2-N+2X), where
  I(N)=((N+1)/N)^2*log(N+1)-3/2-1/N. For a distinct positive shortcut
  prefix consisting of one nonconstant odd run, its complete following
  halving run, and the next odd state, c_p(d)<=2 and
  E(h)>=exp(-1/2)*(N+1)^(1/3). More generally R parity runs give
  c_p(d)<=2R-1. Conversely, even cubic X along cofinal cuts does not
  imply bounded cofinal logarithmic graph mass for arbitrary positive
  integer sequences: z_t=t+1+floor(log_2(t+1)) is a counterexample.
status: proved
tier: 0
depends_on: [L3710]
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3715_lag_correlation_mass_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_proof|_proof]]: Exact fourth moments, complete-run multiplicity bounds and a positive integer counterexample to a count-only converse.

[[theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence/_index|evidence/]]: Independent exact pair-sum and lag-count expansions, complete odd-run returns and the relaxed sequence's finite witnesses.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
moment identity, lower bounds and counterexample at their exact scopes.
Its only non-elementary input is the integer-Hardy rationality argument
retained in [[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|L3710's proof]],
used only for the counterexample's unbounded mass.

**How to verify.** Read the proof and run the exact finite replay in
[evidence](evidence/_index.md). The replay compares lag counts with an
independent pair-sum count and includes both signed and quinary maps.

## Roadmap

The stated lower bounds and source-free counterexample are proved.
They constrain the
[[theory/g1_tower/L3714_positive_real_graph_corrections/_index|complete positive-real construction]]
but do not refute its conditional H1 source estimate. A finite lower
bound does not exclude a larger constant depending on the original n.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|open supplier]]
needs more than coincidence counts: it must control signed higher convolutions.
