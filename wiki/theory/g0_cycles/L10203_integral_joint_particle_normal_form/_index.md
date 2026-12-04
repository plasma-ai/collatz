---
name: theory/g0_cycles/L10203_integral_joint_particle_normal_form
desc: "An exact integral particle representation of a complete constant-height ordinary source, with both full conductors and a telescoping drift."
tags: []
sources: []
id: L10203
statement: |
  For one complete positive ordinary forcing-one constant-height half-pair
  source with H>=1, half clocks (t,a), D=2^a-3^t>0, and an odd number of
  flags at normalized letters greater than H, the coordinates and inverse
  in the proof form an exact integral two-particle representation.
  With Delta=delta*d=(2^(2H)-1)/gcd(2^(2H)-1,l-sigma), P is positive and
  divisible by 2^(H+1), Q is positive odd, and Q=-2^H*P modulo Delta.
  Normal and flipped steps are (3P,3Q+Delta)/2^alpha and its swap.
  The valuation gap is at least H+1, and each flag valuation equals the
  two neighboring flag letters plus the entire intervening normal total.
  The joint full numerator divisibility is exactly the two original
  conductor conditions, with additional gcd tests for exact denominators.
  The stated periodic lattice data conversely reconstruct one ordinary
  return, without asserting its primitive period. The two loud drift
  sums differ by the exact potential in the proof. These are identities
  and conditional reconstruction statements, not an exclusion of E_min.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:35:05Z
---

# theory/g0_cycles/L10203_integral_joint_particle_normal_form

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10203_integral_joint_particle_normal_form/_proof|_proof]]: Argument, exact inputs and scope for L10203.

***

The precise argument and scope are in [[theory/g0_cycles/L10203_integral_joint_particle_normal_form/_proof|the proof]].

**Dependency roles.** The coordinate and affine calculations are proved directly.

**Standing.** Author-recorded, tier 0. No independent review, kernel
verification, or exclusion of the constant-height residual is asserted.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence/main.py
```

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/evidence/_index|The evidence contract specifies the exact inputs, full checks and limitations]].

## Roadmap

The stated identities, conditional certificate or finite controls have no
remaining obligation within their stated scope. The source-conditioned
unit-forcing selector remains open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/_index|the complete-source continuation]].
