---
name: theory/g2_divergence/L11332_linear_growth_envelope/evidence
desc: "A complete integer and rational enumeration of the necessary 207-price local box, including the initial literal bank."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# theory/g2_divergence/L11332_linear_growth_envelope/evidence

[[theory/g2_divergence/L11332_linear_growth_envelope/_index|..]]

[[theory/g2_divergence/L11332_linear_growth_envelope/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L11332_linear_growth_envelope/evidence/main.py`.
This uses the retained L11328 exact helpers and the shared `Checker`.
It reconstructs the first literal bank, proves the actual floor and full-pd
conditions from the convergent continuation, and exhausts all 52358 nonzero
primitive rows with price at most 207. Complete pullbacks and rational
qualities identify the exact minimizing pair. No cached result is read.
Runtime is ordinarily seconds; `--quick` has identical coverage.
The mathematical reduction from an arbitrary pair to this finite box is
on the refutation page. There is no divergent-orbit conclusion.
