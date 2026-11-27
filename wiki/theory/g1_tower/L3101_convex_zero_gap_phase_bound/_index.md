---
name: theory/g1_tower/L3101_convex_zero_gap_phase_bound
desc: |
  Strictly increasing zero gaps bound constant paired deposits by two
  pairs and signed constant-deposit balances by a quadratic function of
  their fixed number of phases, at every common macro clock.
tags: []
sources: []
id: L3101
statement: |
  Let an infinite binary word have strictly increasing distances between
  consecutive zeros, and let a>=3 be odd. For positive integers r,k,L,q,
  suppose rk consecutive macro words have common length L and common
  zero count q. Write E_j
  for their unsigned affine deposits at multiplier a. If nonzero fixed
  integer weights b_0,...,b_(r-1) satisfy sum_h b_h E_(j+hk)=C for every
  0<=j<k, then k<=2r+binom(r,2) when C!=0, and k<=binom(r,2) when C=0.
  In the special unweighted paired case r=2 and b_0=b_1=1, the sharper
  bound k<=2 holds. These statements allow an unrestricted macro alphabet
  and arbitrary starting cut. [map: formal generalized shortcut words]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3101_convex_zero_gap_phase_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3101_convex_zero_gap_phase_bound/_proof|_proof]]: Convex first-zero offsets bound equal-valuation positions and hence
constant weighted deposit sums, with a sharper argument for positive pairs.

***

**Standing.** Proved, tier 0: author-recorded. The
[proof](_proof.md) uses strictly convex first-zero offsets and their exact
dyadic valuations; no independent verification is claimed.

**Significance.** Equal clocks and odd counts do not force long constant
pairs. This obstructs the occurrence hypothesis of
[[theory/g1_tower/L3100_signed_complementary_pullback/_index|L3100's signed
certificate]] without contradicting its conditional algebra. Growing numbers
of phases, varying right sides, and other carry relations remain outside
the theorem.

## How to verify

Read the short proof. The finite equal-clock checks in the evidence for
[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/_index|L3102's diffuse
application]] exercise the paired case; they are not a substitute for the
universal argument.

## Roadmap

The stated bounds have no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|selection
argument]] records the unproved coefficient-size estimate for growing phases.
