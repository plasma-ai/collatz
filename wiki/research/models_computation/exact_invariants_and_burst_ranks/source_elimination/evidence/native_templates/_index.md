---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates
title: "Native inverse-template evidence"
desc: "Exact source-relative native guards, unbounded-template cutoff certificates, moving-cut prices and control fixtures."
tags: []
sources: []
created: 2026-10-29T10:40:00Z
updated: 2026-12-04T04:00:12Z
---

# Native inverse-template evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py|main.py]]: ...

***

## Mathematical owners and standing

The author-recorded claims are
[[theory/models_computation/source_elimination/L12339_four_even_payment_guards/_index|L12339, two four-even payment guards]],
[[theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_index|L12340, complete centered-template limits]],
[[theory/models_computation/source_elimination/L12341_positive_center_preimage_limit/_index|L12341, the positive-center preimage limit]], and
[[theory/models_computation/source_elimination/L12432_whole_excursion_inverse_limits/_index|L12432, two whole-excursion inverse-language limits]].
The shared argument and unresolved merger supplier are in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the native-template source-selection sketch]].
No independent tier or global conclusion is awarded by this driver.

## Reproduction and exact coverage

`main.py` freshly recomputes the author-recorded finite certificates. Its full
default uses `tools.Checker` and `evidence_parser`; there is no quick mode. Every
mathematical guard remains active under `python -O`, and failed computations or
coverage mismatches exit nonzero. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py
```

Inputs are the sibling `late_boundary/assets/fixed_source.json` and the
`regressions()` function in sibling `carry_lifting/util/interacting.py`. That
helper reads the same held fixed source. No discovery beam, cached report, or
private runtime path is an input. Reports are generated only in ignored
`output/`. Python's standard library and the repository tools package suffice.

| Required leg | Recomputed finite coverage |
| --- | --- |
| Half and overlap formulas | 671 identities, four ordinary source rows, retained merger/rank regressions, four complete control cycles |
| Positive guards | 22 identity/normalized-positive checks, classes 7 and 156 modulo 243, 40 ordinary examples with literal clocks, eight trit-transport checks, 108 control identities |
| Normalized negative centers | 18 outer certificates, 421 inner certificates, all nine even phases on each of two sources; maximum final-tail cutoff 187 |
| Two distinct centers | Four configurations, 2,482 inner certificates, both orders on both sources |
| Positive-center first cut | 215 inner certificates, outer cutoffs 187 and 28, maximum final-tail cutoff 188, positive construction at j=156 |
| Inner retuning | 233 initial identity/log diagnostics, 16 configurations, 14,586 inner certificates; c=1,2, both orders and both same-center choices, two sources |
| Moving cuts | Both full surfaces in one report: 124 direct-tail and 230 partial-backtrack candidates; cutoffs 95 and 15; respective maximum tail cutoffs (193,30) and (196,29) |
| Literal algebra and controls | 1,620 algebra checks, 432 synthetic native fixtures, four period configurations, 20 original-source outer log values, four complete control cycles, 26 moving-clock and 22 relational-funnel fixtures |
| Shared lift controls | Exhaustive logarithms for all 728 units at precisions 1 through 6, and five exact-versus-cutoff comparisons |

The normalized-center, distinct-center, positive-center, and fixed inner-retuning surfaces have no price-eligible remaining representatives. Every
moving-cut candidate fails the original price. These results concern only the
specified languages and two fixed ordinary sources. Infinite parameter coverage
uses the necessary bounds and monotone-cutoff proofs in the owning mathematical
text; these programs recompute the finite certificates, rather than replacing
those proofs. Synthetic native fixtures check formulas, not original-source
availability. There is no unrestricted-c, all-word, or all-source conclusion,
and this bundle does not change author standing.

The direct ternary lift checks its generator identities, cancelled digits,
least-representative ranges, monotonicity, and an independent terminal modular
power. Without a ceiling, every reported exponent is exact. With a ceiling,
entries after the first certified cutoff are only lower bounds and are used
only to exclude the corresponding tail. Insufficient precision raises an
error. The shared controls compare those lower bounds with full exact lifts.

`util/README.md` describes the files in `util/`.
