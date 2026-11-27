---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence
title: Evidence for original-price scalar selection
desc: |
  Deterministic exact reconstruction of all-scalar minima, moving prices, phase controls and complete digit-window roots.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:49:30Z
---

# Evidence for original-price scalar selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/main.py
```

The same entry point with `python -O` retains every guard. It uses
`Checker` and exits nonzero on any failure. Four helpers run sequentially
and regenerate all exact inputs; their reports and diagnostics go under
ignored `output/`. No cached report is an input. There is no quick mode,
external source, private path or download. The helpers import the existing
first-return `paid_lifts.py` and `span_controls.py` from their retained
repository paths. All comparisons use integers and exact rational numbers;
floating-point ratios in diagnostics establish no inequality.

| Group | Finite scope |
| --- | --- |
| All-scalar prices | 1150 specified directions; 254 cheaper lifts above the least admissible scalar; 534 near-ceiling directions with 50 such improvements. Full original coefficients, first failures, complete content and paid dual lower bounds are reconstructed. The complete rank-two optimizer is cross-checked against fixed-target affine-line minima. |
| Independent price controls | Entire weighted coefficient boxes of price at most 41 on ECCE at seeds 14, 62 and 94; all 28 primitive directions found agree with the optimizer. Eight phase-family members reconstruct the same-seed failure of uniform epsilon pricing. |
| Dual and density controls | 140 exact asymmetric primitive envelopes; three signed cycles; the eight-block, 1590-letter formal pd tape; exact deposit products and dual recurrences on ternary, signed and native quinary sources. |
| Moving prices | 372 explicit same-source short-return lifts; 4900 nonzero arbitrary genuine ECEC preimages, of which 60 reach at least three quarters of the consumer ceiling and obey the lower bound. |
| Complete digit window | K=3,9,15,21,39,81,123; both explicit root families and 700 deterministic sampled kernel rows (random seed 4348); all coefficients in [-3,3]^5 at y=14 give 16 genuine initial roots. Signed and native quinary controls and the signed vanishing fixed point are separate. |

The bounded enumerations and sampled rows do not prove a universal optimum.
The all-scalar algorithm's proof, and its bounded distortion from the whole
kernel, are on the owning research page. The universal moving-price and
complete digit-kernel statements have author proofs in L4348 and L4349.
Every actual source used here is finite or convergent; the formal tape is
explicitly a formal control. These checks supply no divergent integer orbit,
no same-source unbounded quality and no independent verification tier.
