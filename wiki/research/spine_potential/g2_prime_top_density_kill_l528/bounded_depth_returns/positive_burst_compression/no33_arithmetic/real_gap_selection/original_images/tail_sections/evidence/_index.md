---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence
title: "Exact evidence for terminal-character sections"
desc: "Read-only integer replay of complete original prices, saturated ideals, symbolic descent and terminal-character controls."
tags: []
sources: []
created: 2026-10-29T22:16:24Z
updated: 2026-10-29T22:20:31Z
---

# Exact evidence for terminal-character sections

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/main.py|main.py]]: ...

***

The entry point is `main.py`. It supports [[theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_index|the one-row certificate]],
[[theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character/_index|the explicit character]], [[theory/models_computation/burst_compression/L12729_symbolic_zero_image_descent/_index|symbolic descent]],
[[theory/models_computation/burst_compression/L12730_zero_slack_mixed_original_kernel/_index|the mixed zero-original control]], [[theory/models_computation/burst_compression/L12732_gaussian_edge_tail_escape/_index|the Gaussian edge escape]]
and [[theory/models_computation/burst_compression/L12733_finite_terminal_sections_and_repairs/_index|the finite section proposition]] at author-recorded
standing. It does not independently verify the general proofs or supply
any cofinal lift theorem, actual source acquisition or grammar exclusion.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/main.py
```

The full run checks seven groups and ends with
`ALL CHECKS PASS (7 checks)`. It uses exact integers and rationals through
python-flint, the shared Checker, and the retained corpus complete-original
evaluator under `original_images/evidence/util/model.py`. It reads no
private files and writes no output. A full run takes several minutes with
one thread and fits under 2 GiB. The optional `--quick` skips only the
2048-case scalar-ideal census and labels that reduced coverage; it still
checks the eight explicit scalar-ideal obstruction and repair cells.
Every failed obligation exits nonzero under ordinary Python or `python -O`.

## Inputs and coverage

The 66 useful-row assets contain every polynomial coordinate and the
complete binary prefix. They were constructed by integral elimination,
residual and affine lattice reduction, Gaussian formulas or polynomial
cofactors. The witness itself, not its search output, supports its price.
All equations, both windows, H, tail valuations, complete originals and
native-three/five prices are recomputed. The six general-descent assets
add the explicit W and descended X needed to check the factorization.
The complete prefix is never changed between a row and its evaluation.
No file exceeds 1 MB.

The formula inputs are all order-2,3,4 local words for formal first-jet
characters, all 2048 order-four words for the scalar-ideal census, the
explicit repair cells, four complete character ideals, n=35,40 for
mixed zero-image controls, and n=2,4,8,16 for both Gaussian edges. Their
domains are checked in code and require no external dataset.

`util/lattice.py` constructs the complete integral residual lattice,
checks the HNF transformation, optionally reduces it unimodularly before
lifting, and rechecks every original equation. `util/formal.py` computes
formal jets and complete scalar ideals. `util/arithmetic.py` shares the
original evaluator and implements the exact row-relative certificate.
`util/checks.py` checks all retained witnesses and reconstructs the
formula controls. The code's success is a finite arithmetic result,
not independent mathematical review or a claim about a negative minimum.
