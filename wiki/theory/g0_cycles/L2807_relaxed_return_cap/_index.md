---
name: theory/g0_cycles/L2807_relaxed_return_cap
desc: "A source-bounded 18-state weighted return lowers the original rank of a 15-phase rational cycle and lies outside its 15-state family."
tags: []
sources: []
id: L2807
statement: |
  Let X be the primitive positive unit-forcing rational odd cycle with
  exponent word (1^12,2,3,7), indexed from its anchor 14455403/(13*186793).
  Put q=3^15 and c=5127742. The weighted seed
  (c*X_11+(q-c)*X_12)/q=92857/117 has exactly three transient odd states,
  with exponents (5,2,3), followed by the primitive 15-cycle through 275/13
  with exponent word (1,1,1,1,2,1,2,1,2,5,1,1,1,3,1). All 18 distinct
  visited states are positive and no greater than max(X), while the target
  maximum is 1853/13<max(X). No strict multiplier-power mean of any source
  pair lies on this target cycle, so it is not represented by the family
  constrained to at most 15 distinct visited states. This does not exclude
  other smaller-rank targets within that constrained family.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# theory/g0_cycles/L2807_relaxed_return_cap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2807_relaxed_return_cap/_proof|_proof]]: Literal 18-state return, complete zero-transient exclusion, decorated source recovery and a second period decrease.

***

**Standing.** Author-recorded exact construction, tier 0. The
[_proof.md](_proof.md) gives the full inverse and a second primitive-period
decrease. The source is rational at unit forcing; scaling by its denominator
gives native integer rows with changed forcing.

The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/weighted_controls|complete
bounded family]] already has seven useful five-cycle targets. This result
shows that its state cap omits a different legitimate descent, not that the
bounded selector has no useful output.

**Verification.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence
contract]] retains the exact return chain and checks the omitted zero-transient
case on every source pair and every phase of this target.

## Roadmap

The stated cap counterexample and literal inverse are established at author
standing. Uniform ordinary source coverage remains open.
