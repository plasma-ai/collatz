---
name: theory/g1_tower/L3748_haar_selector_counterexample/evidence
desc: "A reproducible Arb residual certificate pays every inverse tail and the spatial quadrature error for the source-5 Haar counterexample."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3748_haar_selector_counterexample/evidence

[[theory/g1_tower/L3748_haar_selector_counterexample/_index|..]]

[[theory/g1_tower/L3748_haar_selector_counterexample/evidence/main.py|main.py]]: ...

***

The required input is the explicit source 5, m=4, 32768 spatial nodes,
160 inverse coefficients and 96-bit interval arithmetic, fixed in the
checker. Candidates are regenerated and checked in every run. No cached
success or external file is a premise.

Run `uv run --no-sync python wiki/theory/g1_tower/L3748_haar_selector_counterexample/evidence/main.py`.
The full and quick modes agree and take about 15 seconds. NumPy produces
candidate spectral factors; python-flint/Arb checks their residuals,
zero-free property and complete inverse error. The entry point writes
nothing and its checks remain active under Python optimization.

The certified enclosure is strictly inside (0.000811,0.001407).
The [proof](../_proof.md) derives the infinite-tail and quadrature bridge.
Neither execution nor the retained author argument is independent review.
