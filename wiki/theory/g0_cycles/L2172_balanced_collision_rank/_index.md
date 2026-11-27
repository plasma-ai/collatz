---
name: theory/g0_cycles/L2172_balanced_collision_rank
desc: >-
  L2172: odd integer spacing forces a quantitative rank of balanced subset-sum relations, at every cycle spread.
tags: []
sources: []
id: L2172
statement: >-
  For K>=2 distinct odd integers with diameter Delta, let 1<=r<K and let d_r
  be the rational dimension of the span of incidence-vector differences of
  equal-sum r-subsets. Then binom(K,r)<=(floor(r Delta/2)+1)2^(d_r). For a
  primitive positive integer cycle 3y_i+1=2^(e_i)y_(i+1), with r=floor(K/2),
  the effective logarithm premise of L328 implies d_r>K log_2(4/3)-log_2(45
  K^16(K+1)); in particular d_r>=1 for K>=512. This is a forced-zero theorem,
  not cycle exclusion.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:45:14Z
---

# theory/g0_cycles/L2172_balanced_collision_rank

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2172_balanced_collision_rank/_proof|_proof]]: Complete author-recorded argument with its hypotheses and limitations.

***

The [proof](_proof.md) counts lattice-valued subset sums and bounds the
size of a fiber by its affine dimension. It retains the actual shared
integers. A cycle-dependent height bound makes the conclusion independent
of the ratio between the largest and smallest state.

**Dependency and standing.** The cycle consequence consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
logarithm inequality]], at its recorded published-source qualification.
The generic integer-set inequality does not consume it. Both arguments
are author-recorded, tier 0, without independent verification.

**Scope and controls.** Coincident sums are zero relations, never
nonintegrality certificates. Positive unit forcing enters the height
estimate; offset c>0 introduces a factor c, and negative forcing changes
the logarithm defect. Multiplier five has growth base 5/2, which exceeds
the binary subset-count base. The generic fiber bound applies to all
integer controls and contradicts none of them. Rational centers do not
have the ordinary odd-integer sum lattice used here.

**Evidence.** The proof includes the finite base comparison and the
infinite tail as elementary exact inequalities. No computation is a
premise. The external logarithm theorem retains its recorded source
qualification; its proof is not reconstructed here.

## Roadmap

The rank bound is complete at its stated standing. The
[[research/g0_cycles/shared_integer_values/arithmetic_selection|shared-value
selection argument]] still needs an incompatible integer condition from
these relations; their existence alone does not establish one.
