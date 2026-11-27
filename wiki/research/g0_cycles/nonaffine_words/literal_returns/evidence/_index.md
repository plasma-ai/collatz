---
name: research/g0_cycles/nonaffine_words/literal_returns/evidence
desc: "Exact integer and rational checks for weighted returns, pair means, conductor restrictions and spacing controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:23:33Z
---

# research/g0_cycles/nonaffine_words/literal_returns/evidence

[[research/g0_cycles/nonaffine_words/literal_returns/_index|..]]

[[research/g0_cycles/nonaffine_words/literal_returns/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/evidence/main.py

Default and `--quick` run every check, normally within a few seconds. The
entry point uses the standard library, repository `Checker` and parser, and
`positive_convolution/evidence/util/convolution.py`. All paths resolve from
the retained scripts. Every failed obligation returns nonzero under `-O`.
Disposable reports and regenerated JSON go only to ignored `output/`.

The exact witness in `assets/weighted_prime.json` was obtained by modular
selection from the source pair; its selector, forward rows, full denominator
cancellation, target closure, primitive rank, integer clearing and decorated
inverse are reconstructed. A changed inverse weight must fail. The modular
levels through the first accepted witness are recomputed, not read from a
cached success. No private data or search output is a premise.

The four helpers check the nonconstant denominator-13 minimum and all seven
(5,8) necklaces; convolution crossing gaps and both ordered guards; the
residual-seam identity; the complete finite mean graphs of fourteen retained
controls; every bounded rounded return; native/unit normalization; and the
multiplier-power construction. The proved valuation bound makes the small
least-control families complete for the K-state return restriction. It does
not extend their rejection to arbitrary transients.

The universal integer-output and finite-bound arguments are written in L2803.
The half-mean law and the finite modular certificate supporting its repeated
application are written in L2804. No finite control proves ordinary-source
selection, and all evidence is author-recorded rather than independent.
