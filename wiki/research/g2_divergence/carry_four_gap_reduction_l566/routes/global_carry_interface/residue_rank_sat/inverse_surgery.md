---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/inverse_surgery
desc: |
  A distinct integer merge-descent attempt fails at maximal odd-run
  blocks: for every B>=2 and r, arbitrarily large whole survivors
  have no smaller capped predecessor of the endpoint within the
  block's horizon. Unequal-time constructions work on selected
  classes; adaptive supply on a divergent future remains open.
tags: []
sources: []
created: 2026-10-21T06:46:04Z
updated: 2026-10-21T06:46:04Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/inverse_surgery

This is a positive-integer alternative to a rewrite interpretation
in the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]]. The idea is to take the least starting integer among
hypothetical capped divergent orbits. If an actual future value
has a smaller positive capped predecessor, that predecessor has the
same divergent tail, contradicting minimality. This implication is
valid. The tested supplier sought that predecessor at the end of
a maximal-growth block, using a backward path no longer than the
forward block.

The supplier fails even on arbitrarily large integers whose whole
orbits keep the cap. The following argument is author-recorded.
It is a scoped obstruction to the supplier, not a divergent orbit
or an exclusion of all integer surgery.

## The held endpoint obstruction

[[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_index|L920]] proves the exact obstruction for every
B>=2 and r>=1. Put H=(B+1)r. If n>=6^H has actual prefix (1^B0)^r,
its endpoint has no smaller positive capped predecessor reachable in
at most H steps. Equality for a nonempty path requires the same word
and start. Arbitrarily large examples have capped whole futures that
converge to one.

The [[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_proof|proof]] compares every candidate gain
with the unique maximum and bounds the carry exactly. A congruence
construction supplies actual whole-survivor completions. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|finite controls]] check the
stated small complete grids; they are not the parameterized proof.

## Post-mortem and remaining possibility

The intended link used genuine positive predecessors of an actual
future value, so a successful supplier would preserve integrality
and divergence and give a contradiction by well-ordering. It fails
at its chosen endpoint because the forward block already maximizes
gain over the entire allowed backward horizon. Every different
inverse word then has a worse leading coefficient; at large
positive values its bounded carry cannot reverse the comparison.
No more exhaustive search within that horizon can repair this.

The controls converge, so they do not refute a supplier restricted
to the least member of a divergent component. They also do not
rule out a longer backward word, another endpoint, or a surgery
using information from the whole divergent future. Such a repair
would have to prove the longer or different path exists, with its
positive integer start, its cap, and its smaller value together.
None is supplied by the residue labels or the future-floor bounds.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal-time
replacement]] and L964 construct all these properties on selected
arithmetic progressions for every B>=2. Their complete endpoint tests
also show why longer horizons alone, or stopping at the first
nonmaximal block, do not supply them universally. The remaining input
is an adaptive arrival and contraction statement on one fixed capped
divergent future. The same-horizon supplier remains rejected, without
rejecting that open alternative.
