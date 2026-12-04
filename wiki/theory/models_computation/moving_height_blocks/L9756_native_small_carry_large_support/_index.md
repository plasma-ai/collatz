---
name: theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support
desc: |
  L9756: Exponentially many genuine native prefixes have constant normalized carry and linearly many extra bits.
tags: []
sources: []
id: L9756
statement: |
  For every m>=1, form words with m valuations 1 followed by m
  valuations from {1,2}, exactly b=floor(m/2) of the latter equal to 2.
  Set t=2m,a=2m+b and let C be the word carry. Let r be the odd residue
  0<r<2^(a+1) satisfying 3^t*r+C=2^a mod 2^(a+1), and put
  x=r+2^(a+1). These are binom(m,b) distinct positive odd originals of
  height h=a+1, with exactly the prescribed native prefix, every prefix
  iterate >=x, and 0<C/3^t<=1-2*(2/3)^m+(8/9)^m<2. Exactly two
  valuation bits remain to its first block clock. Thus bounded normalized
  carry and the original internal floor do not bound b by a constant or
  O(log h) on native prefixes. No universal unpaid completion is asserted.
status: proved
tier: 0
depends_on: [L9733, L9755]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support/_proof|_proof]]: Proof of L9756, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_index|L9755 supplies the discrete carry support]].
This construction is a lower bound on literal support-list size over
variable endpoints. It gives no lower bound against symbolic support
manipulation or the fixed-endpoint inverse queries of
[[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_index|L9749]].

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the exact affine carry and native source residue interface]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
