---
name: theory/g0_cycles/L12360_binary_first_floor_coverage
desc: "A primitive binary source defeats every modulus-twelve first-positive-floor pair, while a paid short prefix repairs it."
tags: []
sources: []
id: L12360
statement: |
  For every primitive binary exponent word w of length K>=2 and total A
  with 3^K<2^A<4^K, let D=2^A-3^K and N_i be its cyclic numerators.
  Assume N_i>D for every i. For i!=j put
  U_ij=abs(N_j-N_i)/(2^v2(N_j-N_i)*3^v3(N_j-N_i)), and let r_ij
  be the least positive representative of U_ij*D^(-1) modulo12.
  There exist distinct i,j such that U_ij<r_ij*D.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# theory/g0_cycles/L12360_binary_first_floor_coverage

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12360_binary_first_floor_coverage/_refutation|_refutation]]: Exact complete-source counterexample to modulus-twelve first-floor coverage and its paid prefix repair.

[[theory/g0_cycles/L12360_binary_first_floor_coverage/separation|separation]]: Complete-divisor pair transport, binary valuations, past packing and the precise first-floor consumer.

***

**Standing.** Refuted at author standing, tier 0, by the retained
15,601-letter word. The two exact implementations are arithmetic
cross-checks by the author, not independent verification. The statement is
about rational sources; neither L526 nor an ordinary-source selector is
refuted.

**Role.** The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|phase-local sketch]]
uses complete source quotients to seek a contradiction to ordinarity.
The failure concerns the first permitted positive residue value. It does not
exclude translated residue intervals, paid orbit prefixes or other source
languages. In fact the counterexample has a paid prefix of word $311$ and
the finite band of word $3112$ described with
[[theory/g0_cycles/L12361_paid_orbit_band_descent/_index|the conditional band consumer]].

**Verification.** The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|replay account]]
retains the literal source, all-pairs reduction, original rank and repair.

## Roadmap

The universal rational statement is refuted. Selecting a forbidden interval
or a strict return from every least ordinary source remains open.
