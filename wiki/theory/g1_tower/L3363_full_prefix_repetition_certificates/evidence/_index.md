---
name: theory/g1_tower/L3363_full_prefix_repetition_certificates/evidence
desc: "Exact full-prefix repetition forms, complete gcds, roots and coefficient prices."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3363_full_prefix_repetition_certificates/evidence

[[theory/g1_tower/L3363_full_prefix_repetition_certificates/_index|..]]

[[theory/g1_tower/L3363_full_prefix_repetition_certificates/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3363_full_prefix_repetition_certificates/evidence/main.py`.
The check recomputes stages d=2..17 with r_d=8, d=2..8 with
r_d=2^(d+1), and two stages each for the signed-three and
positive-five controls. It uses exact rational affine maps, pulls each
root back to the original bank, replays every parity through its
claimed precision, and checks full gcds and coefficient/source bounds.
Decimal logarithms are displays only. Runtime is a few seconds with
Fraction and the retained exact-kernel helpers; no cached output or
quick reduction is used. The infinite claims follow from the proof's
closed sums and envelope inequalities.
