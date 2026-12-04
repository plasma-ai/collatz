---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence
title: Exact relation-coset evidence
desc: |
  Reconstructs balanced cosets, complete finite optima, nested-bank transport, primitive pullbacks and exact charging counterfamilies with signed/quinary controls.
tags: []
sources: []
created: 2026-10-26T18:15:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact relation-coset evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/main.py|main.py]]: ...

***

The entry point [main.py](main.py) checks the finite formulas behind
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308's complete coset]]
and [[theory/g2_divergence/L4309_cofinal_comb_precision/_index|L4309's arbitrary-precision combs]],
[[theory/g2_divergence/L4310_nested_coset_stabilization/_index|L4310's fixed-front transport]],
[[theory/g2_divergence/L4311_primitive_prefix_pullback/_index|L4311's full primitive pullback]],
[[theory/g2_divergence/L4312_normalized_deletion_local_charge/_index|L4312's residual charging counterfamily]],
the [global optimizations](../optimization.md), the
[index calibration family](../calibration.md), and the
[first-failure controls](../../relation_failures.md).
It supplies finite evidence only; the general occurrence theorem rests
on its written proof.

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/main.py

The default performs every declared check; there is no reduced mode.
It normally takes under five minutes, using one CPU thread and less
than 2 GiB. Dependencies are the repository Python environment and SymPy.
Integers and rational comparisons carry every obligation; floating
logarithms describe results only. Checks use the shared Checker and
remain active under optimized Python.

The input assets contain sources, cuts and balanced coefficients.
The entry point reconstructs every prefix, evaluates each relation at
its original source, checks complete coefficient content, and rejects
zero evaluations before the integer consumer is used.
Integer LLL supplies a unimodular basis, whose determinant, kernel
membership and complementary rank are checked; it is not used as a
proof of optimal coefficient size.

The declared finite coverage is 90 balanced relations, 28 formal-image
and genuine-coset rank tests, seven complete
rank-one optimizations, seven singleton banks, twenty singleton control
banks, twelve globally-pd comb selections with four exact precisions
each, the separate cofactor-95 comb optimization, 1740 rational-line
checks, eight symbolic index-family inputs, and 6138 residue words.
Repeated selections of one comb are counted as selections, not
distinct banks. Additional explicit families check raw-content and
uniform local-charge failures.

Further coverage is 56 nested banks and 45 consecutive tested plateaus,
the exact source-28 plateau optimum, 34 re-rooted banks and 29 deletions,
470 complete coset transports, 9024 nonzero primitive pullbacks,
2700 actual-interval and 1530 arbitrary-word ordered-direction tests.
The local-product checks include 2548 one-time products (with symmetric
degrees two and three), 87 three-time tensors, 1604 nonzero pair minors
and 2260 augmented triples. The opposite affine-minor signs and large
normalized triple generator are replayed at their specified cuts.

These additional inputs are explicit source/cut tuples in
`util/local_limits.py`, `util/nested_banks.py`, `util/front_transport.py`
and `util/curvature.py`; each reconstructs its own finite ordinary
history. They are selected exact witnesses, not random samples or
claims about a divergent history. `util/residual_charge.py` reconstructs
the length-70 source-28 word, checks its complete minors and certifies
three symbolic lifted instances by modular exponentiation. It never
allocates the enormous lifted integer. The corresponding written
proof, rather than three samples, establishes the infinite family.

All odd-content divisors are constructed from checked factorizations.
Each prime factor has a recursive Lucas certificate from its fully
factored predecessor, with modular witnesses checked directly.
Complete multiplicative subgroup orders and CRT conditions then close
the unbounded dyadic tails. The finite optimum and tail certificate
are recomputed together; no cached result is a premise.
Large-precision optima are represented by exact symbolic rational
expressions rather than approximate logarithms.

Disposable output is written only under the ignored output directory.
The retained input provenance and roles are described in
[assets](assets/README.md).
The full replay reports all checks passing, including under Python
optimization. This is author evidence, not an independent verification
or a proof of the target.

`util/README.md` describes the files in `util/`.
