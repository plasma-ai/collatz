---
name: theory/g0_cycles/L12663_depth_balanced_integer_carries
desc: "A same-depth relation with following-depth count balance gives paid integral base-four carries, possibly all zero."
tags: []
sources: []
id: L12663
statement: |
  Let q>=1, c be an odd integer, s_j positive integers and u_j odd
  integers with u_j=-c mod3, indexed cyclically, satisfying
  3^s_j u_j+c=2^(2s_(j+1)-1)u_(j+1). Let a nonzero integer vector epsilon
  be supported on s_j=a, with sum epsilon_j u_j=0 and
  sum_{j:s_(j+1)=b} epsilon_j=0 for every b. Put
  w_b=sum_{j:s_(j+1)=b} epsilon_j u_(j+1), and let b0,B bound the
  following depths on its support. Then w_b is divisible by six and
  sum_b 4^b w_b=0. The recurrence h_(b0-1)=0,
  h_b=(h_(b-1)+w_b)/4 for b0<=b<=B has integral h_b divisible by three
  and h_B=0. There is no assertion that any carry is nonzero or small.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12663_depth_balanced_integer_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12663_depth_balanced_integer_carries/_proof|_proof]]: A same-depth relation with following-depth count balance gives paid integral base-four carries, possibly all zero. Argument and exact scope.

***

This is an algebraic construction, author-recorded at tier 0.
The hypotheses can be supplied conditionally by
[[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|the
ordinary relation theorem]], but the implication here requires no period
bound or external logarithm estimate.

The [_proof.md](_proof.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The identity is complete. The selection and zero-carry exceptions remain
in the [[research/g0_cycles/normalized_quotient_coupling/_index|coupling sketch]].
