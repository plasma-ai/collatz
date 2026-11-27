---
name: theory/g1_tower/L3359_formal_h1_source_price/evidence
desc: "Exact affine shadows, source increments and bounded-state constants."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3359_formal_h1_source_price/evidence

[[theory/g1_tower/L3359_formal_h1_source_price/_index|..]]

[[theory/g1_tower/L3359_formal_h1_source_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3359_formal_h1_source_price/evidence/main.py`.
The deterministic exact-integer/Fraction checks take a few seconds and need
only the repository Python environment. They test affine identities on
convergent seeds 1,2,3,27,97,871,77031; source increments on the consecutive
depth schedule; and the exposed rational constants. They also retain the
bank-free and repelling-shadow controls described in the associated research
notes. No cached result is an input. There is no reduced quick mode; the
infinite descent and Cesaro deduction are the written proof.
