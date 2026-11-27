---
name: theory/g0_cycles/L2806_source_conditioned_word_rule
desc: "An explicit width-nine parity rule lowers the rational control period while fixing retained controls, but fails ordinary integer preservation at 169."
tags: []
sources: []
id: L2806
statement: |
  Let F be the width-nine binary rule whose table is retained in
  wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/assets/source_rule.json,
  using the first input bit on every unlisted window. Let w=(1^12,2,3,7)
  be an odd exponent word and let B(w) concatenate 1 followed by e-1 zeros
  for each exponent e. Then F(B(w))=(11111000)^3. Its positive unit-forcing
  fixed point is 211/13, with primitive odd cycle
  (211,323,491,743,1121)/13, while the source has primitive odd period 15
  and reduced denominator 13*186793. F fixes pointwise every control tape
  in the explicit set C listed in the proof. Reconstructing the image of
  the ordinary integer 169 from its transformed eventual parity tape gives
  4591/3, so this same rule does not preserve all ordinary integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# theory/g0_cycles/L2806_source_conditioned_word_rule

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2806_source_conditioned_word_rule/_proof|_proof]]: Exact control set, parity reconstruction, native cancellation and the ordinary 169 counterexample.

***

**Standing.** Author-recorded finite construction and counterexample, tier 0.
The [_proof.md](_proof.md) computation uses the retained table as exact input,
with literal forward rows and a source-conditioned decorated inverse.

The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/block_codes|word-selection
method]] constructs the table from source windows and fixed controls, without
supplying a target word. It is a conditional native integer construction;
the explicit failure at 169 prevents treating it as a uniform integer map.

**Verification.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence
contract]] describes both the independent table checks and its exhaustive
finite source-window selection.

## Roadmap

The stated finite rule and failure are established at author standing.
Uniform ordinary source-conditioned selection remains open.
