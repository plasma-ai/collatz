---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/evidence
title: Exact carry and real-conditioning checks
desc: |
  Replays the qualifying r=613 archive, dense carry cancellation and
  exact factor descent. Integer residual certificates prove real
  singular-value bounds for the window and its sum-row augmentation.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T14:35:59Z
---

# Exact carry and real-conditioning checks

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/evidence/main.py
```

The default and `--quick` run the same finite checks, expected to take a
few seconds. Python, numpy and python-flint are the repository dependencies;
the driver limits numerical libraries to one thread and writes no files.

The exact input is the unchanged sibling
`restricted_minima/evidence/assets/interleaved.json`. The driver calls
that sibling's `main.py` verifier, which in turn loads the unchanged
`primitive_order_basis/evidence/util/primitive.py` helper. These files,
the literal input, and the shared `tools.Checker` and `evidence_parser`
are the complete local helper interface. No private witness or cached
success output is consumed.

The replay checks the original nine obligation groups: the literal
construction, complete signed scan, actual complexity jump with separate
minimality checks, full/untrapped ranks, recurrence, primitive escaping
generator, integer remainder map, all-witness height bounds, and rejected
corruptions.

Additional checks construct G and both carry multiples from their stated
formulas. They check their original order-window membership, exact
integral division, height decrease, coordinate sums and primitive content.
The forward relation and a constant-tail completion check the telescope
and the exact first discrepancies. A changed discrepancy must break the
zero evaluation. The constant completion is an algebra control, not an
aperiodic rational-value counterexample.

For each of M and its sum-row augmentation A, the program forms the Gram
matrix with exact integers. A floating inverse proposes an integer C at
denominator 2^40. Only the exact inequalities for BC-DI and C stated on
the owning page warrant the spectral conclusion; failed construction or
failed inequalities make the driver fail. No floating eigenvalue or
condition-number estimate is accepted as evidence. The certificate is
reconstructed from the literal matrix on each run, and a changed matrix C
must fail its residual guard.

Finally the literal primitive generator R checks the rational sum-one
vector's height below 700 by the integer comparison
||R||_infinity<700|R(1)|. This is a comparison with real lifting, not an
integral witness of that height.

These are exact finite checks under the owning page's elementary
arguments. They establish no uniform exponential selector, source
irrationality, P5 or L528, and confer no independent tier.
