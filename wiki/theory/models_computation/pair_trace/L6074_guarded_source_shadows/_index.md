---
name: theory/models_computation/pair_trace/L6074_guarded_source_shadows
desc: "Two expanding block languages give smaller actual divergent sources, with full integer guards and exact completion ratios, but neither constructed source joins its original."
tags: []
sources: []
id: L6074
statement: |
  Let T be the positive shortcut 3x+1 map, A_t(n)=3^O_t(n)/2^t,
  and L(n)=lim T^t(n)/A_t(n) when finite. Suppose a positive integer n
  has an infinite itinerary of blocks M0=1101110 and M1=1110110.
  According to its first two blocks 00,01,10,11, respectively, set
  b=(17n-139)/128, (17n-75)/64, (1377n-3143)/4096,
  or (17n-87)/64. Then b is a positive integer, its actual orbit
  diverges, b<(1377/4096)n, and L(b)/L(n) is respectively
  17/128,17/64,1377/4096,17/64. Its eventual odd runs have length
  at most five. If instead n has an infinite itinerary of blocks
  11110111000 and 11110110100, then b=(n-4335)/128 is a positive
  integer with a divergent actual orbit, L(b)=L(n)/128, and eventual
  odd runs of length at most four. All these completions are finite.
  In each construction the orbit of b does not join the orbit of n.
  These are conditional source reductions, not exclusions of either
  language at every positive integer or an all-start JOIN theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6074_guarded_source_shadows

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/_proof|_proof]]: Exact affine guards construct smaller positive sources and determine their completions and nonjoining obstructions.

[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence/_index|evidence/]]: Exact guards, smaller-source recipes, complete finite inverse maxima and control-map tests.

[[theory/models_computation/pair_trace/L6074_guarded_source_shadows/normalization_limits|normalization_limits]]: Complete finite inverse maxima and full-prefix clock checks identify the open step in iterating the smaller-source construction.

***

The [proof](_proof.md) constructs literal positive integer orbits and retains
every divisor in their incoming heads. Smaller completion is useful for a
global minimum over a preserved residual class. It is insufficient for a
minimum restricted to the original joining class: the constructed orbits are
provably outside that class under the stated infinite continuations.

The [normalization limits](normalization_limits.md) record complete finite
inverse-clock tests and the missing closure step. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/_index|source-reduction sketch]]
explains the global-minimum consumer and the cost of an arbitrary prehistory.

## Verification

Author-recorded, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks the literal guards, finite positive
realizers, completion ratios, nonjoining obstruction and control maps.
An infinite-language exclusion is not inferred from these checks.

## Roadmap

The stated conditional reductions are proved at author standing. A general
class-preserving reduction, or a selector placing a global minimum in one of
these languages with a paid entry clock, remains open.
