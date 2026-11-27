---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence
title: Exact P5 translation-energy evidence
desc: Integer cylinder reconstruction, independent literal one-sided counts, exact energies and cross-scale collisions, with signed and base-five controls.
tags: []
sources: []
created: 2026-10-26T07:07:59Z
updated: 2026-10-26T07:07:59Z
---

# Exact P5 translation-energy evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/main.py
```

The default runs every check. It needs Python's standard library and
the shared tools harness, uses exact integers throughout, writes no
files, and takes seconds. A failed obligation exits nonzero, also
under `python -O`.

**Coverage.** The retained [three models](assets/models.json) contain
the full sets at b=12,18,22, the unguarded past sets and their word
multiplicities, and the exact joint and one-sided energies. They
were generated from the complete terminal-depth and positivity
cylinders. The entry point reconstructs them and compares each
complete one-sided set with literal iteration over every ordinary
integer of current depth two or three in its band. The relaxed
energy uses the explicit modulo-16 band autocorrelation, separately
checked against enumeration on b=7.

The cumulative test recomputes full sets and all equal-difference
collisions on bands 3 through 40. It finds 37924 pairs, energy
37924 and zero off-diagonal excess. It does not enumerate a larger
joint-empty window as a proxy for the energy estimate. A synthetic
two-band singleton example has nonzero excess two and tests that
cross-scale terms are retained; it is not a P5-history fixture.

Literal shortcut iteration checks the signed depth-two cycle
5,7,10,5 and the base-five transitions 28 to 88 and 280 to 2188
in the shifted coordinate. The checks retain the changed affine
deposit, multiplier, inverse divisibility and lattice.

**Limits.** These are author checks of finite sets and identities.
They prove no eventual emptiness, no uniform affine discrepancy,
and no asymptotic collision bound. L4250's universal counting
implication is justified by its proof, not by this finite test.
