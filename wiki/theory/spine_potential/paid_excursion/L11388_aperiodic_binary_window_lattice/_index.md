---
name: theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice
title: "L11388: Aperiodic binary windows generate the integer lattice"
desc: "Every fixed window length on every tail of an aperiodic binary sequence spans the full integer lattice, without a quantitative onset or cost."
tags: []
sources: []
id: L11388
statement: |
  If a binary sequence e is not eventually periodic, then for every
  fixed k>=1 and t>=0 the integer span of
  {(e_j,...,e_(j+k-1)):j>=t} equals Z^k. A finite subset of these
  windows already generates Z^k. No bound on its last index or on
  integer representation coefficients is asserted.
  In particular this applies to the carry tape of any hypothetical
  infinite positive integer recurrence qZ_(j+1)=pZ_j+c e_j,
  for coprime p>q>1 and a positive integer c: such a tape cannot
  be eventually periodic.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# L11388: Aperiodic binary windows generate the integer lattice

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11388_aperiodic_binary_window_lattice/_proof|_proof]]: Reduction modulo a prime turns a deficient binary window span into an eventual finite-state recurrence.

***

This is an author-recorded theorem, tier 0. Read the
[complete proof](_proof.md). Its role in the
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/polynomial_lifts|integer-lifting attempt]]
is qualitative: it does not bound a growing window's admission cost.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact evidence]]
checks maximal-minor gcds for the first five window lengths of
Thue-Morse. That illustration proves no uniform onset estimate.
No independent examination is claimed.

## Roadmap

The stated qualitative result has no open proof obligation at author
standing. Applying it to windows of length n-1 using only the first
2n+1 available columns, with small integer coefficients, is open.
