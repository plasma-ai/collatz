---
name: theory/g1_tower/L11123_private_head_floor
desc: Private prime directions force logarithmic graph mass, but a finite parity window can acquire such directions at moving integer realizers without preserving the infinite H1 condition.
tags: []
sources: []
id: L11123
statement: |
  Fix odd a>=3, c in {-1,1}, and a positive shortcut prefix whose marks
  v_t=(a-2)x_t+c are positive. Split its N rows into complete odd-run
  blocks, allowing a final truncated block. Project each head's prime
  valuation vector to primes not dividing 2a. Let K_N count the vectors
  outside the rational span of all the other head vectors at this cut.
  For Z_N=sum_(t<N)s^t chi(v_t) and lambda>=0, normalized Haar measure gives
  integral log(1+lambda |Z_N|^2)>=log(1+lambda K_N/8)/24.
  In particular a cofinal bound by C at lambda=1 forces
  K_N<=8(exp(24C)-1) on those cuts.
  For the native map, every finite parity prefix of one positive integer
  has positive integer realizers in its residue class for which every
  head at any prescribed shorter cut has a private prime direction.
  The latter statement permits the realizing integer to change with the
  prescribed window; it asserts no all-level H1 preservation.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:30:52Z
updated: 2026-10-29T03:30:52Z
---

# theory/g1_tower/L11123_private_head_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11123_private_head_floor/_proof|_proof]]: Separating integer characters and a second-moment event prove the floor; affine parity cylinders and CRT prove the finite realization statement.

***

The [proof](_proof.md) conditions on actual private directions, not on an
arbitrary independent subset of heads. A later head may remove the privacy
of an earlier direction. Neither the lower bound nor the finite realization
theorem forbids an H1-specific upper bound at one original integer.

**Standing and verification.** Author-recorded, tier zero.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/evidence/_index|The evidence]]
recomputes the private directions at source 871, the two finite integer
realizers, and counterexamples to inferring global present domination from
a finite parity window. It does not test an infinite divergent orbit.

## Roadmap

The declared finite-direction bound and moving-realizer construction are
complete. The missing
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/_index|same-source all-level signed estimate]]
is not supplied by them.
