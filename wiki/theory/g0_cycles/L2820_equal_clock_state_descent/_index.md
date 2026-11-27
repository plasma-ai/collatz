---
name: theory/g0_cycles/L2820_equal_clock_state_descent
desc: "Alternating equal-clock blocks jointly supply shorter carry membership and full conductor cancellation, with unbounded rational minimum."
tags: []
sources: []
id: L2820
statement: |
  Use the equal-clock triples P,N displayed in this claim's proof, of
  counts (15,24) and (14,22). For any odd list of these blocks, form
  alternating source tracks U,V and target concatenation F. Suppose
  D=2^(sum F)-3^(length F)>0. Then q(UV)=q(F), with q as in L2817,
  and at every admitted positive odd forcing their complete positive
  odd integer orbits have anchors x=4z+3d, y=4z-3d, z=(x+y)/8.
  If UV is primitive, F is nonconstant and has strictly smaller actual
  period. The balanced r-block construction in the proof, for odd
  prime r>=3, has primitive source period 2*length(F) and unit-rational
  minimum tending to infinity. No ordinary-source coverage is asserted.
status: proved
tier: 0
depends_on: [L2817]
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2820_equal_clock_state_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2820_equal_clock_state_descent/_proof|_proof]]: Equal-clock state exchanges, full conductor equivalence and an infinite primitive positive rational family.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
uses [[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817's conductor and literal-orbit admission]].
There is no independent review or Lean warrant. The large-minimum
rational family is not a family of ordinary integer cycles.

The [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|exact evidence]]
checks the displayed identities, eight mixed examples through 503
blocks, and a different contracting block retaining prime 186793.

## Roadmap

The conditional construction is proved. The
[[research/g0_cycles/nonaffine_words/state_rewrites/_index|whole-source sketch]]
retains the missing ordinary-source supplier.
