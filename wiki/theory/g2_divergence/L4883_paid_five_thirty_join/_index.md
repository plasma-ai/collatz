---
name: theory/g2_divergence/L4883_paid_five_thirty_join
title: "A paid unequal-clock original join"
desc: "An exact positive arithmetic progression admits a smaller ordinary source with the same future at clocks five and thirty."
tags: []
sources: []
id: L4883
statement: |
  For every integer k>=0, let n=26379591+1377495072k and
  m=20562591+1073741824k. Under shortcut 3x+1, the first five
  parities of n are 11101, the first thirty parities of m are
  111110111001010110110110111100, and
  T^5(n)=T^30(m)=66773342+3486784401k. One has 0<m<n and
  3^16 m=2^25 n-74583201. Every n in this progression is divisible
  by three, so no smaller source is an ancestor of n itself; the join
  uses a later common future. Equivalently, a positive n with first word
  11101 for which (2^25 n-74583201)/3^16 is integral belongs to this
  progression and has that paid common-future source. This excludes the
  progression from least positive divergent H2 originals, without an
  occurrence assertion for an arbitrary original.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:16:09Z
---

# A paid unequal-clock original join

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4883_paid_five_thirty_join/_proof|_proof]]: Whole-prefix congruences and strict original-source payment for the guarded progression.

[[theory/g2_divergence/L4883_paid_five_thirty_join/evidence/_index|evidence/]]: Whole-original guard and paid common-future evidence, its exact domain and finite limitations.

***

**Standing.** Author-recorded, tier 0. This is a guarded original-source
operation, not a solution of L528 or a universal inverse selection.

The [proof](_proof.md) checks the whole original congruence, positivity,
strict price and actual parity words. It specializes the unequal-clock
identity recorded in
[[theory/g2_divergence/L4871_original_word_edit_constraints/_index|the original-word edit framework]],
while deriving all arithmetic needed here directly.

## Roadmap

The progression is excluded at the stated least-source scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|whole-original sketch]]
still needs a selection or another paid operation covering a hypothetical
bad original outside this guard. Finite inverse searches prove no such
occurrence theorem.

## How to verify

Read the [proof](_proof.md) and run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4883_paid_five_thirty_join/evidence/main.py`.
The finite replay includes a specified 244-bit original with the full
241-step displayed input floor, besides the small progression checks.
