---
name: theory/g1_tower/L12384_selected_metric_rounding
desc: An exact affine-class rounding radius bounds the complete coefficient norm and primitive original-image price together.
tags: []
sources: []
id: L12384
statement: |
  Let L be a rank-k lattice in Z^D with an integer linear image map
  I:L->Z^2 extended to its real span. Let L0 have finite index in L,
  t in L, and suppose every U in t+L0 has nonzero original value
  I_1(U) C+I_0(U) of the same binary valuation V, where C is a fixed
  positive integer. Let the odd positive integer d divide both components
  of I(U) for all U in t+L0 and for all U in L0. For positive integers
  w_c,w_i embed U as (w_c U,w_i I(U)/d). Given any basis of the embedded
  difference lattice, let b_i* be its real Gram-Schmidt vectors and set
  R^2=(1/4)sum_i ||b_i*||_2^2. There exists a nearest-plane representative
  U in t+L0 such that ||U||_1<=floor sqrt(D R^2/w_c^2) and
  ||I(U)||_1/d<=B=floor sqrt(2 R^2/w_i^2). If g=gcd(I_1(U),I_0(U)),
  its actual primitive bit margin V-v2(g)-bit_length(||I(U)||_1/g) is
  at least V-bit_length(B). If G is a common guaranteed value valuation,
  the corresponding common-floor margin is at least G-bit_length(B).
  No source-independent estimate for R is asserted.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T17:26:18Z'
updated: 2026-10-29T17:37:48Z
---

# theory/g1_tower/L12384_selected_metric_rounding

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12384_selected_metric_rounding/_proof|_proof]]: An exact affine-class rounding radius bounds the complete coefficient norm and primitive original-image price together.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
and the declared exact evidence support the stated scope. No independent
review, cofinal H1 acquisition or whole-target conclusion is asserted.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|owner's exact evidence contract]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|The complete-selection argument]]
uses this result to price one fully reduced contact and its original image.

## Roadmap

The stated construction is proved at author scope. Source-conditioned
cofinal pricing remains open in the linked research argument.
