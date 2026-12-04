---
name: theory/models_computation/pair_trace/L6073_stopped_source_atlas
desc: "For a nonrepeating binary GE prefix, all strict incoming-clock gains occur in the complete pre-contraction walks of lower odd sources."
tags: []
sources: []
id: L6073
statement: |
  For the positive shortcut 3x+1 map and a positive integer n let x_t=T^t(n),
  A_t=3^O_t/2^t and S(m)=min{h>=1:A_h(m)<1}, with infinity
  allowed. Suppose n realizes k>=1 blocks from
  M0=1101110 and M1=1110110, and x_0,...,x_(7k) are distinct.
  Put lambda=243/128. For every 0<=t<=7k one has
  (x_t+1)/A_t<n+287/115. There exists an actual positive incoming
  head into x_t of clock greater than A_t if and only if some odd integer
  m<n and some 0<=h<S(m) satisfy T^h(m)=x_t and A_h(m)>A_t.
  No incoming length or odd-count bound is imposed. If every odd
  m<n has finite S(m), let H(n) be the largest state among all
  those pre-contraction walks and let
  K(n)=min{j>=0:n*lambda^j>H(n)}. No strict gain can occur at
  t>=7K(n) while this nonrepeating GE prefix continues.
  This is a completeness and deadline statement, not a guarantee
  of a gain or an exclusion of infinite positive GE itineraries.
status: proved
tier: 0
depends_on: [L6008, L6016]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:08:37Z
---

# theory/models_computation/pair_trace/L6073_stopped_source_atlas

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/_proof|_proof]]: Shifted completion bounds all eligible sources, and maximal incoming heads can be stopped at their first coefficient contraction.

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/companion_limits|companion_limits]]: Adjacent-source transport is exact, but neither raw nor normalized paired carry is bounded by the original completion excess alone.

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence/_index|evidence/]]: Complete finite stopped-source atlases, full incoming guards, paired recurrence and rational-cycle counterfamilies.

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/integer_selection|integer_selection]]: The two GE error intervals cover their full invariant interval; retaining one original integer is the unpaid restriction.

***

The [proof](_proof.md) gives a complete source restriction and a
conditional finite search. It supplies no reason that the restricted
walks must meet the original path with a greater clock.
[Companion limits](companion_limits.md) records a changed-early-bit
construction, its exact transport, and counterfamilies to two proposed
carry bounds. [Integer selection](integer_selection.md) keeps the
fractional relaxation separate from an actual integer GE itinerary.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies attainment of the maximum incoming clock and noncontracting maximizing prefixes]].
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|L6016 supplies the shifted source inequality]].
Both properties are restated in the proof at the scope needed here.

## Verification

Author-recorded, tier 0. The [exact evidence](evidence/_index.md) retains
the complete finite source walks for four tests by deterministic replay,
their full affine guards, rational controls and positive finite realizers.
No timeout is interpreted as a source contraction, and no finite census
is used to infer a universal incidence theorem.

## Roadmap

The theorem is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/finite_source_incidence|fixed-integer incidence sketch]]
still needs a strict incoming gain or a reason that the same positive
integer cannot continue the GE language. The theorem does not supply
that assertion even when its lower-source atlas is finite.
