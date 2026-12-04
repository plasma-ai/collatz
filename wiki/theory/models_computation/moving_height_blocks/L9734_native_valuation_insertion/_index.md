---
name: theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion
desc: |
  L9734: insertion of prime-power-period valuation bits preserves an actual moving-height block and gives finite word bases at fixed endpoint and count.
tags: []
sources: []
id: L9734
statement: |
  For (d,c) in {(3,1),(3,-1),(5,1)}, let the actual moving-height block of an
  odd x>1 have word (a_1,...,a_t), endpoint z, and prefix carry C_i after
  i odd edges. For 1<=i<=t and m>=1, put Q=(d-1)d^(i-1)m, s=2^Q,
  and x_m=s x+(s-1)C_i/d^i. Then x_m is a larger positive odd integer,
  and its actual block has the same endpoint z and the word obtained by
  replacing a_i by a_i+Q. For fixed t,z and residues a_i modulo
  (d-1)d^(i-1), the set of native block words is upward closed in the
  nonnegative valuation-increment coordinates and has finitely many minimal
  members. No bound on these members uniform in t,z is asserted.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_proof|_proof]]: Positive integer height guards, the full native insertion proof, cumulative carry transport, and the finite minimal-word basis.

***

**Standing.** Author-recorded, tier 0; [_proof.md](_proof.md) includes the
changing-height guard, not only an affine endpoint identity.

**Dependency role.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the signed carry allowance and integer endpoint cap]].
The positive-integer companion proof of the sharper preterminal height
guard is given here.

The construction keeps a whole native word. After the first boundary all
later endpoints of x_m equal the corresponding endpoints of x. Every
member uses its own original threshold throughout; distinct members are
never treated as successive blocks of one source. If x descends by boundary
j, so does x_m. This certifies unbounded parameter families but does not
prove that their minimal representatives all descend within 16 boundaries.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|exact checker tests 1,628 insertions and all five native cycle controls]].

## Roadmap

The insertion theorem and finite-basis conclusion are proved at tier 0.
The [[research/moving_height_block_potential/_index|live construction uses these full-word families as symbolic potential cells]];
a uniform treatment of their minimal representatives remains open.
