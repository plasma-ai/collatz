---
name: theory/g0_cycles/L11666_conditional_two_swap_exclusion
desc: "A defect-ring norm bound conditionally excludes one or two disjoint swaps of a coprime balanced word."
tags: []
sources: []
id: L11666
statement: |
  Let K>=1636, gcd(K,A)=1 and log_2(3)<A/K<2. Suppose Lambda=A log 2-K log 3>1/(512 K^14). Starting with the canonical lower mechanical exponent word of counts (K,A), perform one or two disjoint adjacent changes 12 to 21. The resulting word has conductor greater than 1 and therefore cannot be a positive ordinary cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11666_conditional_two_swap_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11666_conditional_two_swap_exclusion/_proof|_proof]]: Exact argument and limitations of L11666.

***

**Statement.** Let K>=1636, gcd(K,A)=1 and log_2(3)<A/K<2. Suppose Lambda=A log 2-K log 3>1/(512 K^14). Starting with the canonical lower mechanical exponent word of counts (K,A), perform one or two disjoint adjacent changes 12 to 21. The resulting word has conductor greater than 1 and therefore cannot be a positive ordinary cycle.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11666_conditional_two_swap_exclusion/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
