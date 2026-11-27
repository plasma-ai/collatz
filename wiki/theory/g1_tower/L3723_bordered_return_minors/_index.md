---
name: theory/g1_tower/L3723_bordered_return_minors
title: Bordered value minors at a deep-run entry and return
desc: The leading two-state minor gains an unbounded 2-adic valuation before a deep odd run, while the first return-charged nonzero leading minor is odd.
tags: []
sources: []
id: L3723
statement: |
  Let a>=3 be odd, c in {-1,1}, d>=2, and z positive odd, such that
  x_1=(2^d z-c)/(a-2) is a positive integer and x_0=2x_1.
  Iterate the positive shortcut ax+c map and put y_t=(a-2)x_t+c.
  For Delta_k=det(y_(i+j))_(0<=i,j<k),
  Delta_2=2^(d-1)z[2^(d+1)(a-1)z-ac],
  Delta_3=...=Delta_d=0, and
  Delta_(d+1)=(-1)^((d-1)(d-2)/2)z[2^(d+1)(a-1)z-ac]
  [c-(a-1)a^d z]^(d-1).
  Consequently v2(Delta_2)=d-1 and v2(Delta_(d+1))=0.
  The zero interval is empty at d=2. These are value minors of the
  stated actual prefix, not all mixed-window or polynomial minors.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# Bordered value minors at a deep-run entry and return

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3723_bordered_return_minors/_proof|_proof]]: Descending column elimination leaves a two-by-two entry block and an antitriangular residual block whose first return defect cancels the entry valuation.

[[theory/g1_tower/L3723_bordered_return_minors/evidence/_index|evidence/]]: Exact integer Hankel determinants on 69 actual entry-and-return prefixes check both closed formulas, the intervening zeros and cancellation of the entry valuation.

***

**Standing.** Author-recorded, tier 0. The [column-elimination proof](_proof.md)
holds for all parameters in the statement. The
[evidence](evidence/_index.md) checks the formulas by exact integer
determinants on 69 actual prefixes, including both toll signs and
the quinary control. No independent verification is recorded.

The valuation v2 of a nonzero negative integer means the valuation of
its absolute value. Every state and determinant belongs to the same
ordinary positive source x_0. The first-return determinant uses all
coefficients through time 2d; its later entries are not replaced by
an extrapolation of the preceding odd branch.

## Roadmap

The stated entry/return identity is closed at author standing. It
refutes a uniform O(1) valuation bound for all short entry windows,
while showing exactly how this particular leading-minor construction
spends its gain at the first defect. It does not exclude multi-window
minors or supply a two-place analytic continuation theorem. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block L527 sketch]]
still needs its separate cumulative source estimate.
