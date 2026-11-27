---
name: theory/g1_tower/L3448_shallow_burst_bank_exclusion
desc: Exact compression and positive Gaussian forms exclude positive rational banks for a genuine H1 shallow-burst tape.
tags: []
sources: []
id: L3448
statement: |
  Consider the reset tape with deep depths D_i=15i+3 for i>=0,
  with 7i intervening runs of depth two after deep run i, and every even
  gap equal to one. It is positional H1, has infinitely many depth-two
  anchors, and its word multiplier tends to infinity. Its compatible
  dyadic bank rho is not a positive rational number. In particular no
  positive shortcut-T integer orbit, even after an arbitrary fixed prefix,
  realizes this tail. For each n>=1 the proof constructs positive integers
  A_n,B_n<2*3^V_n, where V_n=261n^2-73n+11, with
  v2(A_n+3rho B_n)=414n^2-91n-1. The positive leading norm margin follows
  from 2^46>3^29, and the full original-prefix polynomial is retained.
  No irrationality statement for rho or supplier for arbitrary H1 tapes
  is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577, L3444]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3448_shallow_burst_bank_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_proof|_proof]]: Repeated shallow blocks compress to two quadratic ladders with a positive original-bank polynomial at every order.

[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence/_index|evidence/]]: Exact anchor compression, Gaussian cancellations, denominator exponents, positive evaluations and cyclic roots.

***

**Standing.** Complete author-recorded proof, tier 0. The exact finite
checks challenge the formulas and controls; they are not independent review.

**Dependency roles.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies
the positional clearance and minimum-pd-depth criterion]], and
[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the exact
parameter-series identity for the original integer bank]]. The Gaussian
cancellation and size estimates are re-derived in [_proof.md](_proof.md),
without importing a linear-independence theorem.

This family has genuine shallow bursts. Multiplication by 1-2X^2 cancels
their interiors exactly and leaves two quadratic ladders. The accumulated
shallow toll improves their dyadic precision. The resulting evaluated pair
has two positive coordinates, so it cannot lie on a positive-bank root line.
The proof pays its entire odd clearing denominator and every fixed prefix.

**Controls and integrality.** The actual 3x+1, 3x-1 and 5x+1 constant-bank
cycles retain their roots: the required sign fails or the toll sign reverses.
Every contradiction refers to one fixed original M. Finite positive
realizers and a compatible dyadic bank are not treated as integer realizers.

**How to verify.** Read the proof and run from the repository root:
`uv run --no-sync python wiki/theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence/main.py`.

## Roadmap

The stated family and its fixed-prefix extension are closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning|whole-target argument]] still needs a paid
compression or a short-family estimate for arbitrary actual H1 tapes.
Positional H1 does not supply the block pattern of this theorem.
