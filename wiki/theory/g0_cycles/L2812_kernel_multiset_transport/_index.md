---
name: theory/g0_cycles/L2812_kernel_multiset_transport
desc: "Kernel-multiset word exchanges preserve full fixed-point integrality and require a small multiplicative subgroup."
tags: []
sources: []
id: L2812
statement: |
  Let m>=3 and d be odd integers, with m positive, and let positive-exponent
  words w,w' have the same length K and total A. Put D=2^A-m^K and assume
  |D|>1. Set Lambda={(k,a) in Z^2: 2^a=m^k modulo |D|} and
  N=|<2,m> modulo |D||. If the prefix-point multisets (i,S_i) of w and w'
  agree modulo Lambda, then their carries agree modulo |D|. Thus an integer
  literal cycle of forcing d for w gives one for w', with the same sign.
  If w' differs from w, then N<2KA. In the ordinary nontrivial positive
  case A<2K, so N<4K^2. This is a necessary condition for this exchange,
  not an existence or rank-descent theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# theory/g0_cycles/L2812_kernel_multiset_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2812_kernel_multiset_transport/_proof|_proof]]: Proof of carry transport under kernel-multiset equality and the subgroup-index bound.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
warrant. The [proof](_proof.md) gives the exact quantifiers and the necessary
determinant bound; it supplies no useful exchange on a least ordinary source.

The [[research/g0_cycles/nonaffine_words/cut_batches/_index|source-conditioned word sketch]]
explains the missing nontrivial rank decrease. Its
[[research/g0_cycles/nonaffine_words/cut_batches/failures|changed-forcing controls]]
refute a forcing-independent converse from leastness to a large subgroup.

## Roadmap

The stated transport and necessary bound are proved at author standing.
Uniform availability of an exchange improving the original primitive rank
remains open and is not part of this claim.
