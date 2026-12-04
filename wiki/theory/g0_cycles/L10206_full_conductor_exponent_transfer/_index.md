---
name: theory/g0_cycles/L10206_full_conductor_exponent_transfer
desc: "Exact full-conductor conditions for exponent transfers, their complete failure on three controls, and a successful repeated-block repair at unchanged forcing."
tags: []
sources: []
id: L10206
statement: |
  For a complete ordinary positive source at fixed H, half clocks and
  positive odd forcing f, transferring h positive exponent units between
  two normalized positions changes the complete unsigned and signed
  numerators by the prefix-weight formulas in the proof. With the original
  flags and admissible new letters, ordinary completion is equivalent to
  both reduced full-modulus divisibilities stated there. Every positive
  two-position transfer on the three specified complete words of L10205
  fails the unsigned condition, even allowing new flags afterwards.
  For a repeated normalized word gamma^2, simultaneous replacement of
  both blocks at their original clocks has effective unsigned modulus
  (x-y)/gcd(x-y,f(2^H+1)), while retaining the complete signed modulus.
  On the specified H8 source, the displayed both-block change at the SAME
  original forcing strictly lowers the maximum at unchanged primitive
  literal period 44. Its newly computed actual denominators are (1,5).
  No corresponding uniform forcing-one supplier is asserted.
status: proved
tier: 0
depends_on: [L10203, L10205]
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:35:05Z
---

# theory/g0_cycles/L10206_full_conductor_exponent_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10206_full_conductor_exponent_transfer/_proof|_proof]]: Argument, exact inputs and scope for L10206.

***

The precise argument and scope are in [[theory/g0_cycles/L10206_full_conductor_exponent_transfer/_proof|the proof]].

**Dependency roles.** [[theory/g0_cycles/L10203_integral_joint_particle_normal_form/_index|L10203 supplies the ordinary inverse and the full numerator conventions]]. [[theory/g0_cycles/L10205_complete_flag_rank_minimum/_index|L10205 supplies the fixed-word minimum used as the source of the repeated-block comparison]].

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
