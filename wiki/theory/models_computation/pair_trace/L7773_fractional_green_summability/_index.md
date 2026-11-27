---
name: theory/models_computation/pair_trace/L7773_fractional_green_summability
desc: "The fixed positive-source fractional Green mass is conjectured finite; local feasibility and the large-source portion are already bounded."
tags: []
sources: []
id: L7773
statement: |
  For positive shortcut Collatz let lambda_t(m)=3^{o_t(m)}/2^t, where
  o_t(m) counts the odd steps among the first t actual iterates of the same
  ordinary positive source m. Put v(m)=2^{v_3(m+1)}/(m+1)^(5/4).
  Then sum_(t>=0) sum_(1<=m<2^t) v(m) lambda_t(m)^(1/4) is finite.
  All coefficients are un-killed; the initial weight v is fixed independently
  of t.
status: open
depends_on: ["L7772"]
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7773_fractional_green_summability

[[theory/models_computation/pair_trace/_index|..]]

***

This is an open sufficient arithmetic estimate. By
[[theory/models_computation/pair_trace/L7772_fractional_green_boundary/_index|L7772]],
the omitted m>=2^t contribution is finite, so the assertion is equivalent
to finiteness of the full fixed-v Green mass. If true, it gives a uniform
polynomial coefficient-stopping bound and hence L529 through L6001.
Its necessity for L529 is unknown; it has no strict-weakness ruling.
It is at least as strong as L529 under the stated bridge, with a further
quantitative stopping consequence. The
[[theory/models_computation/pair_trace/L7777_fixed_source_moment_supplier/_index|fixed-block bounded-subsequence supplier]]
retains arbitrary block-dependent constants and is equivalent to L529 at
the recorded carry premise; that weaker sufficient target is also open.

## Evidence and scope

The [[research/spine_potential/fixed_source_phase_discrepancy/fractional_green|finite tests]]
evaluate all sources through 262144 after their actual paths reach the
known positive cycle. Their weighted sums are consistent with the assertion
but bound no infinite tail. The initial local profiles are false; their
failure does not refute this full nonlocal Green estimate.

## Roadmap

Bound the displayed late-source sum. One sufficient replacement is a
uniform bound C*2^(-delta*k), delta>0, on the weighted sums of partial
F_s over each source band 2^k<=m<2^(k+1). Complete ternary or dyadic
period averages do not control the late contribution of each original
source. Retain those atoms when comparing the residue means with integers.
