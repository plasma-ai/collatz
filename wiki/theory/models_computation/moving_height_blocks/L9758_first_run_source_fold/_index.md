---
name: theory/models_computation/moving_height_blocks/L9758_first_run_source_fold
desc: |
  L9758: An unbounded-depth source merger at the actual first block, with an exact complementary inverse plateau.
tags: []
sources: []
id: L9758
statement: |
  For odd x>1 write x+1=2^r*u with u odd, b=v2(3^r*u-1), and y=(3^r*u-1)/2^b. The first r odd edges have word (1^(r-1),b+1), end at y, and occur within the actual first moving-height block B(x). If r=1 then p=y<x; if r=2,b>=2 take p=(3x-1)/8; if r>=3,b>=2 take p=(3x-1)/4. In these cases p is positive odd, p<x, and reaches y in respectively 0 or r-1 edges. If T is the first block's odd count, p reaches B(x) in T-1 edges, so m_T(B(x))<x. In the complementary case r>=2,b=1, the exact run-head envelope is m_r(y)=x; this does not assert equality at the later block endpoint.
status: proved
tier: 0
depends_on: [L9733, L9757]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9758_first_run_source_fold

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_proof|_proof]]: Argument for L9758, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 fixes the actual moving-height clock and exact carry]]. [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 supplies the inverse minimum and its native tail-concatenation transfer]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
