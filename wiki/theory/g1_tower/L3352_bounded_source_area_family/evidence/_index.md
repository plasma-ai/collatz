---
name: theory/g1_tower/L3352_bounded_source_area_family/evidence
desc: Exact two-deposit source, full kernel contact, complete image index, metric area and infinite-source upper bound at five selected orders.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3352_bounded_source_area_family/evidence

[[theory/g1_tower/L3352_bounded_source_area_family/_index|..]]

[[theory/g1_tower/L3352_bounded_source_area_family/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python -O wiki/theory/g1_tower/L3352_bounded_source_area_family/evidence/main.py`.
The default orders are 6,10,20,40,80; `--quick` uses the first three.
The exact arithmetic helper is retained with L3350. Runtime is a few seconds.

Each case generates its parity prefix and later deposits, computes
the entire Hankel determinant and kernel images, and checks the area
identity for multipliers three and five and both source signs.
The logarithmic gap parameter is computed by integer bit length;
no rounded logarithm selects a word. The geometric upper bound pays
the whole infinite positive source. The proof supplies the formal H1
property and all-order asymptotic; the finite grid alone does not.
