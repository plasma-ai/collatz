---
name: theory/g0_cycles/L11664_thirteen_supported_rank_control
desc: "All denominator powers of 13 fail to give a guarded rank descent below the balanced period-five control."
tags: []
sources: []
id: L11664
statement: |
  There is no positive unit-forcing rational accelerated cycle with odd denominator supported only at 13, all phases greater than 1, and lexicographic rank (primitive odd period, maximum) strictly below (5,557/13). The balanced word (1,2,1,2,2) attains that rank and has conductor 13.
status: proved
tier: 0
depends_on: ["L11663"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11664_thirteen_supported_rank_control

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11664_thirteen_supported_rank_control/_proof|_proof]]: Exact argument and limitations of L11664.

***

**Statement.** There is no positive unit-forcing rational accelerated cycle with odd denominator supported only at 13, all phases greater than 1, and lexicographic rank (primitive odd period, maximum) strictly below (5,557/13). The balanced word (1,2,1,2,2) attains that rank and has conductor 13.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11664_thirteen_supported_rank_control/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
