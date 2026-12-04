---
name: theory/models_computation/moving_height_blocks/L9739_four_jump_large_sources
desc: |
  L9739: the universal four-shortcut-jump bound above 2^500 is refuted by explicit exact integers.
tags: []
sources: []
id: L9739
statement: |
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, and let
  J(n)=T^(bitlength(n))(n). Every integer n>=2^500 has J^j(n)<n for
  some 1<=j<=4.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9739_four_jump_large_sources

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9739_four_jump_large_sources/_refutation|_refutation]]: Exact inputs and replay obligations for the four-jump counterexamples above 2^500.

***

**Standing.** Refuted at author-recorded tier 0 by the exact witnesses in
[_refutation.md](_refutation.md). No independent review is asserted.

**Source scope.** This is Conjecture 5.1 of Eliahou, Fromentin, and
Simonetto, [arXiv:2107.11160v4, page 15](https://arxiv.org/pdf/2107.11160v4).
Definitions 1.1 and 1.5 on pages 2-3 specify the jump and original-source
comparison. The HTML and PDF text were checked for these statements;
page-image verification is not claimed. No source theorem is used as a
premise, and no priority or novelty conclusion follows from this filing.

The jump J counts shortcut steps. It is distinct from both the moving
valuation block B and a Syracuse jump counting odd steps.

## Roadmap

The stated four-jump claim is false. It supplies no obstruction to the
open sixteen-boundary statement; the
[[research/moving_height_block_potential/_index|research note proves the convention bridge]].
