---
name: theory/g0_cycles/L2819_coprime_state_maximum_descent
desc: "The unequal-clock state grammar also gives same-period maximum descent on coprime source counts, with unbounded rational minimum."
tags: []
sources: []
id: L2819
statement: |
  Use the P,N triples and alternating tracks of L2818, but take an even
  list containing both block types. Let U,V,F be the two source tracks
  and output, with common counts (t,R), and suppose D=2^R-3^t>0.
  Then q(U)=q(V)=q(F). At every admitted positive odd forcing d,
  all three complete positive odd integer orbits exist, with anchors
  x=(z+5d)/2 and y=(z+3d)/4. The maximum of each source orbit strictly
  exceeds the maximum of F. If gcd(t,R)=1, all three actual periods
  equal t, so either source gives a nonconstant target of lower original
  rank (primitive odd period, odd maximum). For r=2^k>=8, the balanced
  even-block construction in the proof has coprime counts, odd actual
  period, and unit-rational source minima tending to infinity. No
  recognition or coverage theorem for arbitrary ordinary sources is
  asserted.
status: proved
tier: 0
depends_on: [L2817, L2818]
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2819_coprime_state_maximum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2819_coprime_state_maximum_descent/_proof|_proof]]: Complete conductor equality, a source peak above every output phase, and balanced coprime odd-period families.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean
warrant. The [proof](_proof.md) uses
[[theory/g0_cycles/L2818_chain_free_state_descent/_index|L2818's literal state identities]]
and [[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817's all-phase admission lemma]].
The rank is the original (actual odd period, odd maximum).

The [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|exact evidence]]
checks the stated constants and six coprime examples through 256 blocks.
All those examples have native conductor greater than 1. Their size and
coprime counts do not establish ordinary source coverage.

## Roadmap

The conditional maximum decrease and infinite rational family are proved.
Source selection remains open in the
[[research/g0_cycles/nonaffine_words/state_rewrites/_index|whole-source sketch]].
