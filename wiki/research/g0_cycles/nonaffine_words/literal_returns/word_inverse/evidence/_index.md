---
name: research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence
desc: "Reproducible finite rule censuses, complete prime weights, retained source and return witnesses, and inverse-range controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence

[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|..]]

[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/main.py

Default and `--quick` both run the full deterministic check, normally within
several minutes. Arithmetic uses integers and exact fractions. Dependencies
are the standard library, `tools.Checker` and `evidence_parser`, the existing
`literal_returns/evidence/util/` helpers, and their declared
`positive_convolution/evidence/util/convolution.py` helper. Paths resolve from
retained scripts, and every failed obligation remains active under `-O`.

`assets/source_rule.json` is the exact finite table selected from the source
window classes. `assets/return_chain.json` contains the two accepted weighted
return witnesses, including source word, weights and actual clocks. These
are mathematical inputs, not success summaries. The entry point reconstructs
their rows, primitive periods, complete conductor cancellation and source
inverses. It separately reruns the source-table selection and inverse search.

The full check reruns the width-three and width-four rule controls; finite
positive-determinant denominator tests through length 14; single and paired
disjoint block moves; the actual weighted-tail hybrid; target-conditioned
interpolation; source-only window selection; all 1133993 reduced prime weights
under the stated return cap; the complete bounded denominator-13 graph;
inverse layers through their first success; and the exact unrestricted-range
control paths and residue graphs. Each subprocess must succeed before its
fresh products are consumed. Cached output alone cannot pass an entry point.

`verify_new.py` checks the ordinary integer 169 counterexample, both source
and target clocks, and altered-weight rejection. `inverse_density.py` checks
the full primitive source inverse on cycle inputs, not merely recovery with
a free second source coordinate. Its finite driver permits gamma<10000 and
at most 5000 boost trials; exhaustion raises an error and supplies no
mathematical rejection. The general L2805 proof has neither finite restriction.

Disposable products go only to ignored `output/`. The written arguments
establish the universal residue theorem, dense positive inverse construction
and the exact scope of the cap. These finite checks do not prove ordinary
source coverage, and all evidence is author-recorded rather than independent.
