---
name: theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits
desc: |
  When one parity is missing at a first crossing, the
  best probability of naming the site has subsequential
  limits more than a percentage point apart.
tags: []
sources: []
id: L15081
statement: |
  In L15080 use b=r-1 and s=1. Then
  R_(1,1)(1/4)-R_(1,1)(-1/8)>1/100. Consequently
  as r,m-r tend to infinity the optimal success
  probability has subsequential limits differing
  by more than one percentage point.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15080]
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits/_proof|_proof]]: Pair two inverse prefixes at shift minus one eighth.
Prepending zero controls the remaining overlap.
Four trits bound the overlap at shift one quarter.

***

**One missing bit gives an oscillation, even when
the rule has access to the date.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_index|L15080]]
with a single guess and the first $r-1$ parities from
the crossing. For the continuous profile there,
$$
                   R_{1,1}(1/4)-R_{1,1}(-1/8)>1/100 .
$$
Both values occur as subsequential limits.

## Standing

The site law in L15080 is essential. Counting candidate
residues alone gives only the size of a list with
asymptotically complete recovery.

## How to verify

Compare `ph_site_oscillation` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`
and `_crossing_overlap` in `paper/checks/elementary_checks.py`.
The loop uses twenty bits and the first four trits.
The untested tails only enlarge the upper bound.

## Roadmap

The two limits need not be the extrema. There is no
claim that the profile has a continuous distribution
under a uniform ternary shift.
