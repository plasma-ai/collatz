---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence
title: "Selected-section evidence"
desc: "Exact complete kernels, retained integral lifts, original values and finite obstructions."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Selected-section evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The default run checks every retained case. The --quick option has the same coverage. Runtime is normally several minutes on one thread under 4 GiB. Checks are immune to Python optimization and return nonzero on failure.

Assets retain actual point rows, complete prefixes, complete original pairs, native degrees and the larger deletion-ideal input masks. These witnesses were produced by exact HNF transforms and affine reductions; the checker tests their obligations directly instead of treating a saved success summary as evidence. Interior bases are checked against the complete saturated kernel, and their lower-product certificates use exact rational Gram-Schmidt squares. The exterior obstruction exhausts all 75582 relevant coordinate sets. The large ideal test retains the exact masks; the small domains are generated exhaustively.

The full coverage is 48 ternary endpoint rows and 10 native structured/expensive rows; 30 labeled interior bases (27 distinct profiles); 24 boundary replacements with 36 complete originals; 10 exact coarea/adelic identities; 149792 small tropical words and 400 larger profiles; 153784 deletion quotients; and the exact narrow-divisor counterexamples. Native-five prices retain 25^D and 5^E.

Helpers are under util/. The optional affine_endpoint.run construction produces a feasible fibre lift and never certifies a negative minimum. No helper writes to assets during verification. The checker uses the existing profile_sections/evidence/util implementation for literal profile conventions, then checks the complete original formulas directly. Arithmetic is integer/rational python-flint. The main proof of each uniform implication is its mathematical page; finite evidence proves none of L12754, L12757, arbitrary-H2 acquisition, the mandatory language exclusions or L528.
