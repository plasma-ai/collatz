---
name: theory/g0_cycles/L10348_local_first_cost_envelope
desc: The retained eight affine block types satisfy the stronger first-descent cost at every eligible local pair.
tags: []
sources: []
id: L10348
statement: Take any of the eight block arrays in research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/assets/decorated_blocks.json,
  append their common prefix (1,1,2), and iterate its literal affine rows from any real source x>=1543209887. For each eligible
  adjacent pair of positive ascent runs starting in the original block, including partial first or following runs, define
  r,v by n+1=2^(a+1)r and n_next+1=2^(b+1)v at their source boundaries, with intervening exponent e>=2. Then r,v>0, 3^(a+1)r+2^(e-1)-1=2^(b+e)v,
  and U=2^(3b)(3^(b+1)v+1)^3/(2^(6a+6)r^10)<10^(-34). The full-run finite reduction has 270 pairs. This is a local affine
  envelope and asserts no integer-cycle exclusion.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T23:48:52Z'
updated: 2026-10-29T23:55:35Z
---

# theory/g0_cycles/L10348_local_first_cost_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10348_local_first_cost_envelope/_proof|_proof]]: The retained eight affine block types satisfy the stronger first-descent cost at every eligible local pair.

***

**Standing.** Author-recorded proof and exact rational checks, tier 0. The block arrays are explicit inputs; the theorem does not assume a claimed ordinary integer cycle.

The [_proof](_proof.md) gives monotonicity and partial-run coverage. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|The default evidence]] recomputes all 270 full pairs and their exact bound.

## Roadmap

Combined with the positive block-boundary enclosure in the counterexample construction of L10337, the envelope shows that adding U does not repair that rational flatness supplier. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|whole-cycle sketch]] still needs ordinary shared integer propagation.
