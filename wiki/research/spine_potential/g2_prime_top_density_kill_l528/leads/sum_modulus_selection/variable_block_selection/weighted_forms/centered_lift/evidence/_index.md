---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence
title: Exact evidence for centered weighted lifting
desc: |
  Direct rational convolution checks the centered integral lift and
  numerator content. Literal finite cylinders check its valuation.
  The retained overlap construction fails its fixed box on one hard
  prefix, while two deflated forms give a finite joint certificate.
tags: []
sources: []
created: 2026-10-21T00:03:55Z
updated: 2026-10-21T00:07:06Z
---

# Exact evidence for centered weighted lifting

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778's
centered lift and conditional forcing]] and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/_index|overlap
construction's exact scope and post-mortem]]. The infinite counting and
eventual forcing arguments are proved in the claim, not by this driver.

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence/main.py
```

The full run uses integers, rational fractions and exact FLINT matrix
rank. Its expected runtime is under a minute. It writes no files and
requires no PDF or network. `--quick` omits the r=3 exhaustive grid
and both degree-256 overlap-family reconstructions; it still checks
the retained two-row witness directly.

The finite coverage is:

- Every binary prefix of length 3r for r=1,2,3: centered entries and
  row-height sums; exact diagonal equivalence; integral numerator
  coefficients and their height; order by direct convolution; and
  tail-coefficient valuation on a declared continuation.
- Sixteen literal positive cylinders at r=1,2,3,4, keeping actual
  individual depths and the finite telescope, with the evaluated
  integer and its valuation checked independently. Their first two
  macros are also removed to check the shifted prime-three seed
  identity, its exact valuation, the leading numerator congruence,
  and actual nonzero evaluations whenever that sufficient test applies.
- Box-count inequalities for r=1,...,64 and p=1,2,3,4; these test
  formulas and boundaries, not the infinite dimension theorem.
- The exact split matrices, overlap relations and integer quotient;
  the constant and fourteen-bit failed-closure controls; and wrong
  negative-row scaling, omitted lift powers and excessive content
  removal, each required to fail its intended identity.
- The literal 511-bit source from the existing normal-plane asset.
  Both specified overlap rules are rerun at r=128. Their primitive
  integer outputs satisfy the order equations but all miss the
  respective stated boxes. This is an algorithm-specific failure,
  not a lattice lower bound.
- The two integer coefficient vectors in
  [chain_pair.json](assets/chain_pair.json), selected by the deterministic
  centered overlap rule. Their lifted, primitive and monomial-deflated
  pairs are checked directly, including their nonzero evaluated
  determinant, valuation losses and exact size bounds for z<=2^33.
  Full mode also checks that they are exactly columns 125 and 128
  of the reconstructed family.

The driver uses the older
[normal_plane_obstruction.json](../../evidence/assets/normal_plane_obstruction.json)
for that source prefix, without changing its obstruction or standing.
The new asset is mathematical coefficient data, not a success receipt.
Its finite certificate asserts neither an infinite positive realizer
nor a uniform escaping selection. All conclusions remain author tier 0.
