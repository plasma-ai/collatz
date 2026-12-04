---
name: theory/models_computation/moving_height_blocks/L9740_two_syracuse_jumps
desc: |
  L9740: the universal two-Syracuse-jump bound above 2^5000 is refuted by explicit sparse binary inputs.
tags: []
sources: []
id: L9740
statement: |
  Let S(n)=(3n+1)/2^v2(3n+1) on positive odd integers and let
  J_S(n)=S^(bitlength(n))(n). Every odd n>=2^5000 has J_S^j(n)<n
  for some 1<=j<=2.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9740_two_syracuse_jumps

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9740_two_syracuse_jumps/_refutation|_refutation]]: Sparse binary sources with Syracuse first-jump descent index three.

***

**Standing.** Refuted at author-recorded tier 0 by n=2^5314-1-2^5298.
The [_refutation.md](_refutation.md) states the exact native replay.

**Source scope.** This is Conjecture 5.2 of Eliahou, Fromentin, and
Simonetto, [arXiv:2107.11160v4, page 15](https://arxiv.org/pdf/2107.11160v4).
Definitions 3.1 and 3.3 on pages 10-11 specify the odd-step jump and
comparison. HTML and PDF text were checked; page-image verification and
any priority conclusion are not claimed. The source supplies terminology,
not a theorem premise.

The number of odd edges in J_S is the current bit length. This is not the
valuation-sum stopping rule used by B.

## Roadmap

The stated two-jump claim is false. The moving-height D16 problem remains
open, with its own exact stopping convention.
