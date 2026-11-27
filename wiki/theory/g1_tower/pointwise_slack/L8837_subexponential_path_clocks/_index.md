---
name: theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks
desc: |
  Fixed-dimensional arithmetic forces subexponential cumulative clocks in the path model.
tags: []
sources: []
id: L8837
statement: |
  Assuming the published fixed-dimensional estimate of Evertse (1984),
  Theorem 2, every infinite path of positive integer banks and tolls
  prime to six, with fixed m_0=M, D_i,K_i>=2,
  2^K_i m_(i+1)=3^D_i m_i+C_i, log2 C_i<=951K_i/1000,
  and log2 m_j-log2 M<=(log2 3-1)B_j+c for one finite c,
  satisfies lim_(j->infinity) log2 B_j/j=0, where B_j=sum_(i<j)K_i.
  No bound uniform in the dimension of Evertse's theorem is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_proof|_proof]]: Complete author-recorded argument for L8837.

***

## Statement and standing

The [_proof.md](_proof.md) consumes
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2,
display (14), at each fixed dimension]] and derives the stated necessary
clock restriction. Standing is proved, tier 0, with that published
theorem an explicit external premise. Its underlying Subspace Theorem
is not rederived here; no independent verification of the source is
claimed and the library's read status is unchanged.

The order of limits is essential: first j tends to infinity for a
fixed window length, and only then is that fixed length allowed to
be arbitrarily large. The result does not bound the constants uniformly
in dimension, prove K_max=o(B_j), or exclude the slow-clock regime.
[[research/spine_potential/pointwise_slack/failures|The window analysis]]
records those limits.

## How to verify

Read the complete specialization and limiting argument. This is not
a computational result and no finite experiment warrants the limit.

## Roadmap

The conditional deduction is complete. Removing the slow-clock
regime requires a different uniform arithmetic estimate.
