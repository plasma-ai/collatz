---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence
title: 'Exact auxiliary-kernel checks'
desc: |
  Portable exhaustive small-profile checks, saturated bases and finite height counterexamples.
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:16:25Z
---

# Exact auxiliary-kernel checks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/main.py|main.py]]: ...

***

The owner is [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|the kernel-geometry argument]]. Its rank and
nonvanishing theorem is L4990; its minor-divisor theorem is L4991. The
checks are author evidence at finite scope, not independent review.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/main.py
```

The entry point uses exact integers, Fraction and python-flint, through the
repository environment and tools.Checker. It runs each check under Python
optimization as well, so failed obligations do not depend on bare asserts.
Expected runtime is under three minutes. The --quick flag retains the full
finite coverage. Products go only into ignored evidence/output/.

- ranks checks 128, 1024 and 8192 complete profiles at n=4,6,8, including
  the extra next-row bit, and cofactor orders 24,32,48,64,72,80.
- evaluation checks the actual rational evaluation map and polynomial
  multiplication kernel on all 64 and 512 profiles at n=4,6.
- lattices checks exact unimodularity, kernel annihilation and the
  covolume/content identity for zero, one, binary-digit parity and seeded
  random profiles at n=4,6,8,12,16,20,24,32, including restricted supports.
- minors compares every column injection and every minor at n=4,6,
  checks further cases at n=12,24,32, and replays the singular-block,
  nested-support, geometric-series and signed/quinary controls.

Every input is reconstructed deterministically. The implementation's LLL
transform is checked exactly and a full saturated kernel basis is required;
a mere list of nullspace vectors is insufficient. Floating covolume logs and
timings are descriptive only. These finite checks do not establish a
uniform height bound, general P5 exclusion or a fixed-source H2 bridge.
