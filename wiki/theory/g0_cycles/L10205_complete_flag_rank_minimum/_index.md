---
name: theory/g0_cycles/L10205_complete_flag_rank_minimum
desc: "A full-residue dynamic program certifies a global flag-only original-rank minimum when its one-phase bound is attained."
tags: []
sources: []
id: L10205
statement: |
  Fix H>=1, positive normalized letters alpha of half clocks (t,a) with
  2^a>3^t, positive odd forcing f, and an integral complete unsigned sum.
  Among all odd flag sets supported at letters alpha_i>H, ordinary
  admission is exactly q_M(f)|K, with q_M(f)=(2^a+3^t)/gcd(2^a+3^t,f(2^H-1)).
  The block-sign dynamic program in the proof gives the least admitted
  signed numerator at any selected phase. If its completed word attains
  the resulting one-phase lower bound as its full maximum, that word
  globally minimizes the maximum among all admitted flag choices.
  For primitive normalized alpha every such literal period is 2t, so this
  is a minimum of the original rank. The specified two 652-letter controls
  attain this certificate at flags {2,10,316} and {2,12,316} respectively,
  at their original changed forcings. At unit forcing q_M(1)>2^(m-1),
  where m is the number of eligible columns; this alone implies neither
  residue injectivity nor a second admitted word. The specified H8 control
  has the separate exhaustive 32-choice minimum in the proof. No universal
  unit-forcing selector or E_min exclusion is asserted.
status: proved
tier: 0
depends_on: [L10203, L2373, L2379]
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:35:05Z
---

# theory/g0_cycles/L10205_complete_flag_rank_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10205_complete_flag_rank_minimum/_proof|_proof]]: Argument, exact inputs and scope for L10205.

***

The precise argument and scope are in [[theory/g0_cycles/L10205_complete_flag_rank_minimum/_proof|the proof]].

**Dependency roles.** [[theory/g0_cycles/L10203_integral_joint_particle_normal_form/_index|L10203 supplies the ordinary inverse and the full numerator conventions]]. [[theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_index|L2373 supplies the complete long source word and its original forcing]]. [[theory/g0_cycles/L2379_complete_word_residue_interval_obstruction/_index|L2379 supplies the mask183 word obtained by transporting the actual flags]].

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
