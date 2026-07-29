---
name: g0_cycles/L281_degree2_window_engine/evidence
desc: |
  Machine evidence for L281: the symbolic engine (Lemma T stepper,
  Q[L3] responses) against an independent direct big-int checker --
  closed form, reads, gamma pins and eta ratios on grids to w ~ 2^180;
  the quotient vanishing battery (56/72 per template); realized vs
  symbolic responses (exact for log-free monomials, certified
  containment for a_L ones); hand-derived degree-1 rows; the gauge
  gameability witness and gauge-fix checks; and the nine-member D2-2
  inertness leg. Exit 0 = green.
tags: []
sources: []
created: 2026-07-23T18:05:31Z
updated: 2026-07-25T00:56:51Z
---

# g0_cycles/L281_degree2_window_engine/evidence

[[g0_cycles/L281_degree2_window_engine/_index|..]]

[[g0_cycles/L281_degree2_window_engine/evidence/main.py|main.py]]: Two
independent implementations run against each other -- the symbolic Lemma-T
stepper and a raw big-int direct checker -- across checks C1-C5: exact
closed-form window reads and gamma pins on grids, the vanishing quotient
battery, Lemma R realized-vs-symbolic responses (exact integer equality for
log-free monomials, certified-enclosure containment for a_L monomials), the
Lemma G gameability and gauge instance at (K, m) = (2, 2), and the nine deep
Lemma D2-2 members. Exact arithmetic throughout; default (full grid) ~7 s,
`--quick` ~1 s.

***

`main.py` is deterministic (exact arithmetic, built on the shared
`tools` harness). Default run ~7 s (all six templates, both signs,
w up to ~2^180, ~400k checks); `--quick` ~1 s (K = 2 templates,
reduced grid). Exit 0 iff every check passes.
