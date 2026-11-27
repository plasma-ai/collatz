---
name: theory/g2_divergence/L11544_guarded_return_atlas
title: A guarded return atlas with unbounded runs
desc: Two short returns and one all-length family preserve the same affine source;
  bounded odd-count defect also suffices for divergence and bounded full depth.
tags: []
sources: []
id: L11544
statement: >-
  In shifted positive shortcut coordinates put I=110, K=011, g=9/8.
  At state Y=(27/4)X+27 with next target block I, the target returns
  IIKI, IKI and I^3 K^s I^2 for every integer s>=2 have guarded native
  source words 111100001111, 101001111 and the words specified in the proof,
  returning to the same state. Every infinite concatenation on one positive
  ordinary input and its fixed positive ordinary source makes that source
  diverge and gives complete D<=42 from the return-state entrance; the two
  short returns alone give D<=24. The state is reached from Y=X/4 with
  next block I after four I blocks and source word 011111111111.
  More generally, if one positive ordinary source is advanced three letters
  per target I/K block and its cumulative source odd count is
  2r+e_r-e_0 with l<=e_r<=u for all r, then it diverges and has
  complete D<=9(u-l)+12. No input-language acquisition or original payment
  is implied by this conditional return statement.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# A guarded return atlas with unbounded runs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11544_guarded_return_atlas/_proof|_proof]]: Guarded return states, a literal self-loop and the bounded-defect consumer.

***

The [proof](_proof.md) is author-recorded, tier 0. D is the complete depth
supremum defined in [[theory/g2_divergence/L11543_original_deep_common_futures/_index|the originally paid application]],
which uses these same affine transitions to obtain literal joins.
The [[research/g2_original_source_carry/original_atlas/evidence/_index|exact evidence]]
checks all return identities, full guards, positive originals, burst boundaries
and the native signed and quinary controls. No independent review is claimed.

## Roadmap

The stated conditional theorem is closed. A fixed-original supplier on the
unrestricted I/K alphabet remains open, as explained in the
[[research/g2_original_source_carry/original_atlas/_index|whole-target sketch]].
