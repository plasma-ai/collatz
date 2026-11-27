---
name: theory/g1_tower/L12389_formal_h1_block_controls
desc: Formal H1 admits divergent real source sums and arbitrary shallow-gap tolls with no fixed-term bounded-height compression.
tags: []
sources: []
id: L12389
statement: |
  In an infinite parity word, let d_t be the number of consecutive odd
  symbols starting at time t, zero at an even symbol. Call t formally
  present-dominated when 3d_t-2t=max_(u>=t)(3d_u-2u). The following
  words have attained future maxima and d_t tending to infinity along
  all sufficiently late formally present-dominated times.
  (1) Concatenate O^(i+8) E^floor(7(i+9)/5), i>=1. Its positive
  odd-index source F has divergent real sum F(2/3).
  (2) At stage i concatenate O^(4i+8) E and then i blocks
  O E^(1+epsilon_(i,j)), with arbitrary bits epsilon_(i,j). Along this
  family d_t/k_t tends to zero at present-dominated times, where k_t
  is the cumulative odd-step count. Among its i-block shallow stretches
  with exactly floor(i/2) long gaps there are binomial(i,floor(i/2))
  distinct full affine tolls at the same odd count and total length.
  Consequently no fixed K, linearly bounded nonnegative exponents,
  and integer coefficient heights exp(o(i)) can express every such
  toll as a sum of at most K terms c 2^u 3^v. Repeated OE blocks
  nevertheless have the exact two-term toll
  4^ell Y_out=3^ell Y_in+2(4^ell-3^ell), Y=x+1.
  These are formal parity-word controls, not positive integer H1 orbits.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T19:50:00Z'
updated: 2026-10-29T19:56:01Z
---

# theory/g1_tower/L12389_formal_h1_block_controls

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12389_formal_h1_block_controls/_proof|_proof]]: Complete future-score comparisons prove formal H1, while positive deposits and injective parity tolls give the two controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) checks the full
eventual formal H1 quantifier, including shallow points. It does not supply
a positive integer counterexample to L527.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|complete evidence entry point]].
It checks finite clearances, complete affine tolls, repeated-block identities
and the single 400-step positive realizer used by the contact tests.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/price_controls|The source-control argument]]
uses these families to locate the missing ordinary-integer input in real
summation and fixed-term grouping. Neither route is excluded at greater scope.

## Roadmap

The formal controls are proved at author scope. Convergence or compression
using the additional arithmetic of one actual positive H1 integer is open.
