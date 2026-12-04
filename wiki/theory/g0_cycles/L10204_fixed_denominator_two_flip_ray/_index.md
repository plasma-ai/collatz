---
name: theory/g0_cycles/L10204_fixed_denominator_two_flip_ray
desc: "A fixed-denominator family of ordinary two-flip windows has fixed valuation tags but unbounded scale and vanishing local harmonic mass."
tags: []
sources: []
id: L10204
statement: |
  At H=40 there is the explicit infinite family, indexed by all integers
  u>=0 in the proof, of positive odd forcing-one windows with normalized
  word (41,41) and both columns flagged. Every phase has actual reduced
  sum denominator 2^40+1 and difference denominator (2^40-1)/3.
  The two incoming particle valuations v2(3Q+Delta) equal 82; the post-flip
  tags (v2(P),v3(Q)) remain (41,6) and (41,1). Particle scales are unbounded,
  Q_i/P_i tends to 1, and the sum of the two loud logarithms tends to zero.
  No closed ordinary source, odd-twist return or crossing-seed reachability
  is asserted. The family refutes only the local scale or positive-mass
  substitutes with these hypotheses, not a full-source exclusion.
status: proved
tier: 0
depends_on: [L10203, L2378]
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:35:05Z
---

# theory/g0_cycles/L10204_fixed_denominator_two_flip_ray

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10204_fixed_denominator_two_flip_ray/_proof|_proof]]: Argument, exact inputs and scope for L10204.

***

The precise argument and scope are in [[theory/g0_cycles/L10204_fixed_denominator_two_flip_ray/_proof|the proof]].

**Dependency roles.** [[theory/g0_cycles/L10203_integral_joint_particle_normal_form/_index|L10203 supplies the ordinary inverse and the full numerator conventions]]. [[theory/g0_cycles/L2378_finite_ordinary_high_event_paths/_index|L2378 supplies the explicit two-flip base path, also checked directly here]].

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
