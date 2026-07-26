---
name: g2_divergence/b2/L32_class_a_statistics/evidence
desc: |
  Machine evidence for L32: exact-integer certification of every
  load-bearing inequality -- the 3^200 < 2^317 certificate,
  contraction-rate arithmetic, rational e-bounds, the heavy-word
  count bound for depths k <= 400, the N1/N2 thresholds with a
  failing-boundary control, and genuine-T membership spot checks
  including the Terras-bijection cross-check.
tags: []
sources: []
created: 2026-07-23T20:10:07Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/b2/L32_class_a_statistics/evidence

[[g2_divergence/b2/L32_class_a_statistics/_index|..]]

[[g2_divergence/b2/L32_class_a_statistics/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~0.4 s full /
~0.1 s --quick): the Fact 0 certificates (3^200 < 2^317, rational
e-bounds, e^4 < 64), the Fact 1 contraction arithmetic, the exact
binomial heavy-word bound #heavy(k) <= 2^k exp(-k/200) for k <= 400
with a tightness control, the N1/N2 thresholds with the j = 23
failing-boundary control, and genuine-T membership (Ax1-Ax3 plus the
Terras-bijection residue-class cross-check).

***

One entry point. `main.py` certifies the proof's entire non-rational
and combinatorial load by exact integers and Fractions: Fact 0's three
inputs, the Fact 1 contraction arithmetic, Fact 2's heavy-word count
bound (depths to 400, with a tightness control), part (ii)'s N1/N2
thresholds (with a failing-boundary control at j = 23), and the
genuine-T membership constants including the Terras-bijection
cross-check against tools' class_word.
