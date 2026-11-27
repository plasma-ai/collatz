---
name: theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence
desc: "Exact elementary consumer, original-source and transport checks, with finite sharpness and valuation-window countertests."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence

[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|..]]

[[theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence/main.py`
from the repository root. It uses the shared `Checker` and otherwise only
Python integer and rational arithmetic. The deterministic seeded domain
contains 2233 nonzero independent pairs and 22330 actual transports across
the nine declared sources in `util/pc_coupled.py`, including the native-five
13 cycle and signed-three source -5. Seventeen zero or dependent sampled
pairs are explicitly excluded. Additional exact fixtures test the necessary
window/converse distinction and exponent-one boundary. Runtime is ordinarily
seconds, and `--quick` runs the same domain.

The driver checks complete contents, the exact residual-core identity,
localization, the coupled estimate, both original qualities and tuple
invariance. It does not check Evertse's published proof or turn the finite
samples into a proof of the elementary general identities; that proof is
on the claim's proof page. It supplies no cofinal literal rows.
