---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence
title: 'Exact arithmetic-precision checks'
desc: |
  Rerunnable finite CRT, periodic, Padé, lattice and pd-certificate tests.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Exact arithmetic-precision checks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/main.py
```

The entry point documents the complete finite domains and runs every helper
under python -O. Explicit Checker failures remain active. No cached output
is an input; all witnesses and profiles are reconstructed from the exact
definitions in the retained code. Output is disposable and ignored.
Dependencies are the prepared repository's NumPy and SymPy packages, the
standard library and tools.Checker. The expected runtime is under three
minutes. Both default and quick modes retain the full declared finite scope.

The structural leg reconstructs 11312 marked periodic CRT cases for
multipliers three and five, 44594 maximal periodic factors through run 45,
the complete starred band-60 sets and their retained nonzero selected edge,
and ordinary globally pd families at r=1,2,5,13,34. The Padé leg checks the
exact affine dictionary, coefficient annihilation, denominator clearing and
nonzero remainder formulas at its listed orders. The fitted rectangle leg
retains both the negative m=3n witnesses and the positive m=18n repairs.
The auxiliary lattice leg tests every local binary profile at n=4 and n=6,
and the digit-parity profiles at n=4,8,12,16,24,32,48. It checks actual
integer kernel membership, rational image determinants and certified margins.

These are finite author checks, not independent verification. The infinite
periodic and affine-run conclusions follow from their proof pages. The
uniform two-image estimate, full marked P5 count and fixed-source H2 count
remain open. Positive signed and quinary cycle controls are retained.
