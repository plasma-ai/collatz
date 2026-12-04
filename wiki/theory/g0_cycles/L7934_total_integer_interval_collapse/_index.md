---
name: theory/g0_cycles/L7934_total_integer_interval_collapse
desc: "A cyclic total chain of positive integer intervals contains a literal periodic row."
tags: []
sources: []
id: L7934
statement: |
  Let t>=1, alpha_i>=1 be integers with a=sum alpha_i>t, indexed modulo t.
  Let I_i be nonempty finite intervals of consecutive positive integers.
  Suppose F_i(n)=(3n+2^nu_2(n))/2^alpha_i is an integer in I_(i+1)
  for every n in I_i. Then each interval has width at most two, every
  restriction F_i|I_i is nondecreasing, and there is a positive periodic
  integer row R_i in I_i. Its odd cores form a literal 3x+1 cycle
  represented by a positive t-word of exponent total a.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7934_total_integer_interval_collapse

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7934_total_integer_interval_collapse/_proof|_proof]]: All-width reduction and order preservation force a literal periodic row.

***

The [proof](_proof.md) reduces every interval to width at most two and excludes
all cyclic reversals. The composite has a fixed point by finite monotonicity.

**Standing.** Complete author-recorded proof, tier 0, without independent review.
This is a consumer, not a construction of intervals from an ordinary source.
Singleton intervals are permitted; the adjacent-strip height bound of two
cannot be imported for them.

**How to verify.** Read the proof and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/_index|finite counterexample checks]].

## Roadmap

The theorem extends the width-one consumer in
[[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_index|L7925]].
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/_index|source-cover obstruction and detached prefix attempt]]
explain why retaining both exchanged source rows inside these intervals is
impossible and why a detached supplier remains open.
