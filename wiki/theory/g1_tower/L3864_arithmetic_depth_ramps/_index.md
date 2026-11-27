---
name: theory/g1_tower/L3864_arithmetic_depth_ramps
desc: A complete signed Padé price excludes integer realizers of arithmetic increasing-depth words with constant even gaps.
tags: []
sources: []
id: L3864
statement: |
  Fix integers h,b,g,r>=1 and sigma in {+1,-1}, with
  z=2^(h+b+g)/3^(h+b)<=1/8. Suppose positive odd integers
  u_0,...,u_(5r) satisfy
  2^(h+b(i+1)+g)u_(i+1)=3^(h+bi)u_i+sigma*(2^g-1)
  for 0<=i<5r. Put H_r=b*(13r^2-7r+2)/2+(h+b)*(3r-1) and
  V_r=b*(21r^2-7r)/2+5r*(h+b+g). Then
  2^V_r <= 2*3^H_r*(3^h*u_0+2^g-1).
  Consequently no positive integer orbit of the shortcut 3x+1 map,
  or of the shortcut 3x-1 map in its positive y=x-1 chart, has
  consecutive maximal odd-run depths eventually h+bi with fixed
  b>=1 and all intervening even gaps of one fixed length g>=1.
  In particular the formal word 1^(16+i)0, i>=0, has no one
  positive integer realizer. No arbitrary-H1 exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:14:50Z
---

# theory/g1_tower/L3864_arithmetic_depth_ramps

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3864_arithmetic_depth_ramps/_proof|_proof]]: Explicit Gaussian correction, complete denominator price and least-residual valuation exclude arithmetic depth ramps.

[[theory/g1_tower/L3864_arithmetic_depth_ramps/evidence/_index|evidence/]]: Exact coefficient, valuation, height and original-source checks for the ramp exclusion.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or
solution of L527 is claimed. The finite height inequality and its infinite
prescribed-word consequence are proved in [_proof.md](_proof.md), without
an imported irrationality theorem.

The proof uses one fixed positive integer bank, keeps the entire finite
endpoint, and compares the ordinary and binary absolute values of the same
nonzero integer. The decisive coefficient is positive because 2^21>3^13.
The negative-toll chart keeps its sign; the multiplier-five construction has
a negative decisive coefficient and supplies no analogous exclusion.

[[theory/g1_tower/L3591_diffuse_birth_capacity/_index|L3591 supplies a
formal increasing-depth word used to test diffuse source storage]]. The
present realization exclusion concerns that word; it neither consumes nor
invalidates L3591's separate storage theorem.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/_index|The paid-prefix argument places this exact
case within the still-open arbitrary-H1 consumer problem]]. Its general
comparator retains every denominator prime, full common factor and primitive
height. Its nonvanishing condition is indispensable on control cycles.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3864_arithmetic_depth_ramps/evidence/main.py`.
The exact finite checker reconstructs Gaussian coefficients and finite
ordinary-integer realizers, and verifies denominator, residual, endpoint and
height prices. It does not certify the infinite theorem by enumeration.

## Roadmap

The stated case exclusion is complete at author standing. Extending it to
arbitrary depth sequences requires the paid selection described in the
linked research; bounded perturbations and periodic repetitions are not
covered by this theorem.
