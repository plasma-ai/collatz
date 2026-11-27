---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/evidence
title: Exact inputs for the boundary arithmetic tests
desc: |
  One complete signed seed, three modular residual occurrences and separate integer controls support finite height and formal-word diagnostics.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Exact inputs for the boundary arithmetic tests

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/evidence/main.py
```

The driver takes a few seconds, uses exact integers and fractions,
requires only the standard library and repository Checker harness,
and writes no files. Its checks stay active under Python optimization.
The full finite scope is stated in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/arithmetic_tests|the arithmetic note]].
There is no quick mode and no asymptotic conclusion.

The assets are mathematical inputs, not saved success summaries:

- `assets/signed_fixture.json` retains a=40806, its actual future word,
  exit depth, four switches, reduced seed and power-target pairs,
  exact precisions, heights and signed totals. The checker reconstructs
  Z_a, every forward anchor and the complete greedy-root pullback.
  Repeated huge evaluations are recomputed instead of stored.
- `assets/lifts.json` retains the explicit seed residues, full preceding
  prefixes, residual-word intervals and raw and primitive forms for
  three modular-only occurrences. The checker selects all three and
  fails if that domain changes. It preserves null full evaluations.
- `assets/fixtures.json` retains nine distinct ordinary-integer histories
  on 3x+1, 3x-1 and 5x+1, including their twelve residual occurrences.
  The checker replays the shifted lattice and full evaluations.

The parameter fixtures specify finite future words and lift their exact
parameter congruences. All required inputs resolve relative to this
evidence folder. The compact signed fixture retains the parameters and
primitive records while replacing large stored integers with their
explicit formula. No hash pin or saved PASS result is used.

The raw-form check enumerates all 2046 words of one through ten blocks.
The formal-word test uses the explicit 160-block Thue–Morse word and
512-bit modulus, searching all degree-two polynomials with coefficient
magnitudes at most 64. Its finite absence of a small relation is not
an algebraic classification. None of these diagnostics is a premise
of L4101's universal finite-history lifting theorem.
