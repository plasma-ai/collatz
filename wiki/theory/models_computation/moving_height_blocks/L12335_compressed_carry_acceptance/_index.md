---
name: theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance
desc: |
  L12335: The terminal residue, middle-carry bucket and survival bit do not determine exact acceptance on an admitted native height-9 population.
tags: []
sources: []
id: L12335
statement: |
  At height h=9, restrict to actual odd originals in the native core A_9
  with first-nine-bit odd count k=7. Retain their actual first bit 1 and
  propose terminal word 111, of length and count ell=d=3 and carry C_s=19.
  Use the isolated endpoint candidate from L12156, requiring middle
  length M=5 and count e=3, and let C be its required middle carry.
  The truth of C in C_(5,3) is determined by the tuple
  (C_s mod27, floor(C/2), y>=2^9*z/3^7), where z is the candidate endpoint
  and y its raw first-tail odd endpoint. The original x is not an
  additional argument of this proposed acceptance rule.
status: refuted
tier: 0
depends_on: [L12156]
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:19:35Z
---

# theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance/_refutation|_refutation]]: Exact author argument with its native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0; no independent review or formal
verification.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/main.py --phase carry_moment
```

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared evidence contract]]
states its exact scope, arithmetic, dependencies and runtime. It computes
fresh native populations and retains all checks under Python optimization.

**Refutation.** [The exact collision](_refutation.md) has state
(19,29,true) at x=737 and x=895 but different membership decisions.
The native core is defined by the four guards on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]].
[[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156 supplies the candidate interval and exact middle-language criterion]].

## Roadmap

The stated compressed rule is refuted. Source-dependent exact recognition
and paid upper covers remain available. The
[[research/moving_height_block_potential/source_carry_phase/carry_states|carry-state argument]]
proves fixed-precision membership collisions on an unbounded language,
without asserting that every such pair passes every native core guard.
HIGH, D16 and convergence are not refuted.
