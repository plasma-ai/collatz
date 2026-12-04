---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/evidence
title: Exact costed-completion evidence
desc: |
  Reconstructs retained raw banks, checks content multiplicities and all-scalar costs, and replays completion, positive-lift and distinct-bank controls.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact costed-completion evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` on [main.py](main.py), or use the same
command with `python -O`. The entry point states the exact finite domains,
dependencies and resources. All required obligations remain active under
optimization. Default coverage is complete; no quick mode is provided.
Expected use is one CPU thread, under 4 GiB and ten minutes.

The checks use exact integers and rational comparisons. SymPy proposes
factorizations; a recursive full-order Lucas check certifies every prime
factor used in divisor optimization. Floating statistics in the rise-phase
control are descriptive only and do not support inequalities in the proofs.

The raw-bank asset contains eight complete finite inputs identified by
ordinary seed, depth and starts. Every row, contact, full content, zero
row and completion modulus is reconstructed from its seed. Each associated
ternary orbit is replayed through the cycle, including its global pd checks.
The valuation asset keeps the actual source-5120 counterexample; it is also
reconstructed. These inputs were selected by finite integer orbit searches.

The main obligations are complete content divisibility on 32061 forks,
the explicit surplus-exponent counterexample, exact two-row divisor searches
and first-budget thresholds, all-scalar three-row minimization compared with
3165 actual-bank directions and 8629 small integer-map directions,
46812 odd-completion cases, charged zero-class optimization, the compact
lift-family constants and global-pd tail reduction, and complete budget-24
distinct-bank comparisons with individual-bank controls.

The infinite statements are proved on the claim pages L4317--L4320.
No computation asserts divergence, an infinite H2 property of a comparison
map, or a useful-height selector on a fixed positive divergent source.
Outputs go only to ignored `output/`; cached output is not evidence.

`assets/README.md` and `util/README.md` describe the files in those
folders.
