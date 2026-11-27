---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence
title: "Exact evidence for paid source classes"
desc: "Replays intrinsic extension, complete quotient content, exact positive and separating witnesses, rational rounding and full-tape normal identities."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:44:45Z
---

# Exact evidence for paid source classes

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/main.py
```

The default is the complete deterministic suite; there is no quick subset.
It uses Python integers, `Fraction` and the repository's `python-flint`,
on one CPU, normally several minutes. The shared `Checker` remains active
under `python -O`; failure gives a nonzero exit. Products go to ignored
`output/` or `--output-dir`. No numerical optimizer or external source is
required to replay the certificates.

The seven stages check:

1. 486 extension branches, all required T1 and guarded GE next steps,
   the degenerate pair example, and the GE unit-value inequality.
2. Genuine pairs at T1 $h=32$, GE $h=7$ and the one nested source
   $h=126$, all four shifts, full bank and quotient contents.
3. Nine stored ordinary quotient-lift records, each with its uncentered
   and centered vector: 18 exact contact, charge and price checks.
4. 68 positive filters and 39 separating witnesses, including all-lag
   verification of both finite width counterexamples.
5. The 16 original and nested joint ledgers, 18 exact positive-basis
   rounding constructions, and 41 nonnegative full-price gap identities.
6. Nine variable-multiplier actual-path ledgers with native controls.
7. 112 normal determinant identities and all nonzero tested cofactor prices.

`assets/` contains exact coefficient vectors and integer separators extracted
from finite constructions. These are mathematical inputs, not cached success
logs. The input groups are `quotient_lifts`, `positive_difference`,
`positive_rounding`, `positive_faces`, `nested_filters`,
`higher_differences`, `higher_rounding`, `width_two_separator` and
`width_three_separator`, each as JSON lines. The checker reconstructs each
source and contact from its fixed mathematical specification. Floating
summaries, search statistics and search-status messages are discarded.
For recorded rounding inputs, `unreduced_coefficients` preserves the full
integer vector before its complete coefficient-gcd division; both the
divisor and the resulting primitive vector are checked.

Stored rounding vectors are checked as exact positive vectors, including
their full price; the additional rounding stage independently recomputes
a complete basis and rational coordinates from those exact positive points.
It does not certify an optimizer's maximal face or widest positive margin.
Strict separators are tested by exact inequalities, with the stipulated
source-positive support retained for higher differences.

The complete earlier degree-128 fixture and literal battery remains at
the parent `weighted_content/evidence/main.py`; its original coverage
is unchanged. This entry point supplements it. Neither suite proves
same-source infinite selection, any literal exclusion, or H2 coverage.
