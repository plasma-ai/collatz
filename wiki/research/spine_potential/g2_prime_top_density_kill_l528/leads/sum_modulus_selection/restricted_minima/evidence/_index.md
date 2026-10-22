---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence
desc: |
  Exact replay of the interleaved r=613 window: complete signed score,
  actual jump and rank certificates, a monic recurrence and primitive
  quotient generator, and bounds on every integral modular witness.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T12:50:33Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence/main.py|main.py]]: ...

***

`main.py` verifies the finite example and algebraic certificates used by
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|the
restricted-minimum investigation]]. It uses the literal periods, prefix,
polynomials and remainder row in `assets/interleaved.json`.
The input was constructed by interleaving two sign periods and selecting
an actual full/untrapped low-score jump window before computing heights.
Replay uses no random generator or discovery log.

The default run checks the complete signed scan, both minimal recurrence
orders through independent coefficient/augmented-system ranks, direct
full/untrapped window ranks, the geometric-sum recurrence and its consumed
order, the dimension of the restricted kernel, primitivity and escape
of its generator, every column of the polynomial remainder map, the
retained row's norm and both exact height bounds. Perturbing the recurrence,
the primitive generator or the retained remainder row must be detected.
`--quick` runs the same checks; the finite input is small enough that
no reduced mathematical coverage is needed.

The universal implication from the row certificate to a bound on every
escaping vector is proved in the owning page's monic-quotient argument.
The program checks all its finite hypotheses. It does not enumerate the
infinite lattice, prove an eventual bound, or verify the geometry-of-numbers
source theorem.

Arithmetic is exact integer, rational-polynomial and prime-field arithmetic,
using python-flint with one thread and the shared `tools.Checker` harness.
The unchanged `primitive_order_basis/evidence/util/primitive.py` beside
this research folder supplies the signed scan, complexity profile and
finite-field rank routines; no primitive order-basis calculation is consumed.
All inputs resolve by paths from this entry point. Nothing is written.
From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence/main.py
```

Expected runtime is a few seconds. A failure exits nonzero, including
under `python -O`. These are author checks, with no independent
verification or change to claim standing.
