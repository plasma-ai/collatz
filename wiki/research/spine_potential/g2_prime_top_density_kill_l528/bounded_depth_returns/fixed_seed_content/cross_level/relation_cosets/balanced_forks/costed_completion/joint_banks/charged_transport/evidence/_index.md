---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence
title: Exact evidence for charged exit transport
desc: |
  Reconstruct ordinary-source shears, raw mixtures, content, valuation thresholds and finite scope controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T04:06:46Z
---

# Exact evidence for charged exit transport

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence/main.py
```

The same command with `python -O` retains every obligation. All helpers
use explicit failures rather than removable assertions. Runtime is below
one minute, one thread and under 4 GiB. Output JSON goes only to ignored
`output/`; no cached file is consumed. Python integer and Fraction
arithmetic carries the checks. The block root decimals are illustrative,
with separate exact rational brackets and inequalities.

## Inputs and scope

The complete input cases (source, multiplier, sign, length) are
(704,3,+1,600), (28,3,+1,400), (77032,3,+1,700),
(837800,3,+1,800), (63728128,3,+1,1200), (22,5,+1,1500),
(4,3,-1,50). Every prefix, exit and raw coefficient is recomputed.
The helpers specify the stopping cutoffs, selected indices, coefficient
budgets and requested precisions; no temporary input is required.

- `util/completion.py` checks 692 exit completions, including 60 with
  noncoprime source and odd suffix; 685 products and transport identities;
  moving kernels; the multiplier and all-scalar dictionary counterexamples.
- `util/common_squares.py` checks 685 first differences, 678 exact common
  cancellations, 671 formal quadruple zeros and late valuation thresholds,
  14 sparse banks, 10 banks from global pd anchors, 471 local pd
  inequalities, 126 priced lifts at requested extra precisions
  1,4,8,16,32,64, and 24 positive-cycle controls. The globally pd data
  use their proved terminal 2,3 cycle, not a finite future truncation.
- `util/cancellation.py` exhausts 396518 primitive two-prefix coefficient
  pairs capable of positive excess, under budget1024 on 18 selected pairs.
- `util/block_controls.py` enumerates both signs through16 blocks and
  checks exact residue, minimum-source and digit-deletion controls.
- `main.py` additionally checks the displayed witness constants,
  nonmonotone odd clearing, and general noncoprime kernel moduli on
  sources2..64 through20 steps.

The proof pages establish the universal algebra and conditional limits.
Finite tests do not give a divergent ternary source, a useful moving-height
law, or independent verification. See the [whole sketch](../_index.md)
and [failure scopes](../scope.md).
