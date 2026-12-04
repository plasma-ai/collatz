---
name: theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope
desc: |
  L9757: An exact finite rational lower envelope for native ancestors at any fixed odd depth.
tags: []
sources: []
id: L9757
statement: |
  Let S(n)=(3n+1)/2^v2(3n+1) on positive odd integers and let m_D(y) be the least positive odd z with S^l(z)=y for some 0<=l<=D. For D>=1, m_D(y) is the minimum of y and the positive integral values (2^A*y-C)/3^l from words of length 1<=l<=D whose valuations all lie in 1..E_D, where E_D=bitlength(3^D)-D and C is the exact word carry. For every native block y to z with t odd edges, m_(D+t)(z)<=m_D(y). At a fixed original x and endpoint n=x(P+Q), division by x gives an exact piecewise rational affine potential in P+Q and 1/x. Strict inequality m_D(n)<x certifies a merger with a smaller positive integer, not necessarily boundary descent.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_proof|_proof]]: Argument for L9757, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the exact native word carry and the fixed-original affine coordinates]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
