---
name: theory/g0_cycles/L2828_positive_pair_conductor_obstruction
desc: "Bounded positive dyadic two-phase sums retain the prime 186793 on the rational period-15 control; an explicit all-pair sum terminal closes every seed without descent."
tags: []
sources: []
id: L2828
statement: |
  Start from the rational positive unit-forcing cycle with word
  (1^12,2,3,7), q0=2428309=13*186793 and maximum
  M0=2188171493/q0. At each stage form a seed
  oddpart(2^u*x_i+2^v*x_j), i!=j and u,v arbitrary integers,
  strictly below the current maximum. Allow arbitrary literal
  transients followed by a positive cycle of no larger primitive
  odd period and strictly smaller maximum. Every admitted cycle
  retains 186793 in its reduced denominator and has counts (15,24);
  no finite sequence lowers period below 15. In addition the word
  (1,1,2,1,2,1,3,1,2,1,2,1,1,4,1) has conductor q0 and maximum
  169026569/q0; all its 105 unweighted pair-sum seeds close under
  literal iteration without lowering (primitive odd period, maximum).
  These statements concern the specified rational domain only.
status: proved
tier: 0
depends_on: [L2392]
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T00:21:21Z
---

# theory/g0_cycles/L2828_positive_pair_conductor_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_proof|_proof]]: The minus-one dyadic logarithm obstructs positive pair cancellation, with a complete 105-seed terminal.

***

**Standing.** Author-recorded proof and exact finite replay, tier 0.
No independent examination or Lean warrant is claimed.

**Dependency role.**
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392 supplies the conductor-specific period and clock exclusion]].
Its seed operation subtracts two positive terms. The
[[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_proof|present proof checks the different modular equation for their sum]].

The [[research/g0_cycles/nonaffine_words/native_traces/_index|source-sum supplier tests]]
retain this obstruction beside a successful finite family of half
sources. The terminal has odd period and is outside that half-source
family. Neither result supplies or refutes ordinary coverage.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/main.py`.

## Roadmap

The stated rational obstruction is complete at author standing. A
source-dependent ordinary selector is outside its hypotheses.
