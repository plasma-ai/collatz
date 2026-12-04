---
name: theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation
desc: |
  L9780: open high-height weighted continuation that would force an actual descent through thirty-two boundaries.
tags: []
sources: []
id: L9780
statement: |
  For the moving-height accelerated odd 3x+1 block B with 1 absorbing,
  define E_j(h) as the odd x in [2^h,2^(h+1)) with B^i(x)>=x for
  1<=i<=j, and W_j(h)=sum_{x in E_j(h)} sqrt(B^j(x)/x).
  For every integer h>=71 and j=1,...,31,
  W_(j+1)(h)<=(7/3)(29/30)^h*W_j(h).
status: open
depends_on: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_conditional|_conditional]]: The open weighted continuation implies high-height thirty-two-boundary descent, conditional on no model substitution.

***

**Standing.** Open. No native population comparison proves this
inequality. The [conditional argument](_conditional.md) shows it would
give a boundary below the unchanged original through 32 for every
source of height at least 71. With the separately assumed convergence
of all positive integers below 2^71, it would imply Collatz by ordinary
strong induction. This page does not verify that finite base.

The necessity of this weighted statement for Collatz is unknown. It is
not claimed as a strictly weaker intermediate target. It neither proves
nor refutes the distinct sixteen-boundary assertion.

The
[[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|native first-block estimate supplies the j=0 inequality]]
for the conditional argument, while
[[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_index|the extreme first-word region has a proved absolute two-block budget]].
The
[[theory/models_computation/moving_height_blocks/L9779_weighted_drift_refutations/_index|all-height and prefix-cell strengthenings are false]].
These facts specify the remaining scope; none proves this open row.

## Roadmap

The [[research/moving_height_block_potential/weighted_population|editable weighted sketch]]
retains the exact source-dependent two-word CRT incidence, full carry,
controls, and the intermediate first-word region still requiring an
aggregate estimate. Its absolute two-block alternative is not silently
substituted for this relative inequality or its 31 later transfers.
