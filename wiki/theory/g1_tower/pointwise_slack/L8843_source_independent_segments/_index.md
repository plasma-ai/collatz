---
name: theory/g1_tower/pointwise_slack/L8843_source_independent_segments
desc: |
  An open source-independent finite-segment estimate with a sufficient geometric consumer.
tags: []
sources: []
id: L8843
statement: |
  There exist integers k0>=2 and a real B0>=0 such that every finite
  positive integer path m_0=M, 2^K_i m_(i+1)=3^D_i m_i+C_i, with
  M, all banks and tolls prime to six, D_i,K_i>=k0 and
  log2 C_i<=951K_i/1000, satisfies, for N=sum_i K_i,
  N-log2 M-sum_i log2 C_i
  <=(1/100)(N+log2 m_n)+(1/50)N+B0.
  The same k0 and B0 work for every length and every source;
  no real-envelope hypothesis is imposed on the finite segment.
status: open
depends_on: []
created: 2026-10-28T04:58:45Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/pointwise_slack/L8843_source_independent_segments

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Scope and consumer

This is the estimate U. No source theorem is assumed to provide its
uniform constant. The complete geometric consumer in
[[research/spine_potential/pointwise_slack/segments|the segment
analysis]] proves that U would imply the target infinite-path
exclusion with h=k0. It pays all initial and terminal banks using
the original envelope. K tending to infinity does not imply D
tending to infinity; the consumer uses the existential choice of h.

[[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|L8844]]
refutes every k0<=41. The seven-edge floor cycle of
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0, unreviewed) refutes every k0<=99, so U can hold only with
k0>=100. Neither refutes the existential statement.
The source-dependent constant in
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]]
cannot be reused for varying segment sources without another bound.

## Roadmap

Repetition forces .97N_0-log P<=0 on any floor cycle at the cutoff,
whereas its floor gives at least .019N_0>0. Thus U excludes every such
cycle, a separate consequence beyond testing one infinite path with
K_i tending to infinity. The target still has its own
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|fixed-bank
cycle-ladder obligation]]. No single repeated cycle tests that target.

A unit toll meets the floor, so U also excludes unit-toll cycles at
its cutoff. Their existence at unbounded depth, the open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]],
would therefore refute U, by
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]].

A one-source version U_phi with the original envelope and a constant
B_(M,c,phi) has a direct positive-margin consumer. It is a different
statement: its constant cannot be reused on changing segment sources.
The [[research/spine_potential/pointwise_slack/profiles|separate supplier
scopes]] retain this distinction and the original statement above.

U is open. Fixed-dimensional exceptional-space confinement is not
a uniform bound for all lengths, sources and exceptional solutions.
No strictly weaker-than-exclusion classification is asserted.
