---
name: theory/models_computation/pair_trace/L7790_six_weight_summary_propagation
desc: "Full parent windows, source packing, fixed top layers and six-step suffix multiplicities do not form an invariant six-weight phase class."
tags: []
sources: []
id: L7790
statement: |
  For n=10 let c_(o,r) be nonnegative integers, 0<=o<=10, 1<=r<=3^o,
  with r not divisible by 3 when o>0. Let c agree with the literal positive
  Collatz phase multiplicities for o>=8, and sum_r c_(o,r)=binom(10,o).
  Require theta=2^10 r/3^o>=max(1,ceil(log_2(3^o/2^10))) for every
  occupied cell; sum_{theta<=t}c_(o,r)<=floor(t) for every t>=0; and
  c_(o,r)<=sum_j N_(k,j)(r) binom(10-k,o-j) for 1<=k<=6,
  where N_(k,j)(r) counts positive k-step inverse words with j odd inputs.
  Set Z(x)=sum_(o,r)c_(o,r)6^o 1_{x in r+3^o Z_{>=0}}, K(R)=sum_x Z(x)(R-x)_+.
  Assume K(j3^h/2^10)<(j3^h/2^10)6^h/2 at every parent window,
  j=ceil(log_2(3^h/2^10)), 3^h>2^10.
  For Z'(x)=Z(2x)+6 1_{x=2 mod3}Z((2x-1)/3), the corresponding strict
  half-budget inequality holds at every depth-eleven window.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7790_six_weight_summary_propagation

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_refutation|_refutation]]: Refutation of L7790: Full parent windows, source packing, fixed top layers and six-step suffix multiplicities do not form an invariant six-weight phase class.

***

This statement about a declared formal class is refuted by the exact
integer profile in the [refutation](_refutation.md). The refutation is
author-recorded, tier 0. It does not refute
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|S6 for actual ordinary sources]].
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|full preceding-source matching]]
keeps information absent from the declared class.

## Verification

Run the [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|shared exact evidence entry point]]. It reads only
the integer cells of the retained profile, reconstructs the literal fixed
layers, verifies all constraints with integers and Fractions, and checks
the strict child violation. No solver or optimizer success flag is used.

## Roadmap

The declared propagation statement is refuted. Full suffix capacity and
height-compatible ordinary-source assignment remain a live repair;
this counterexample does not decide their uniform payment.
