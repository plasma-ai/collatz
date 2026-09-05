---
name: theory/g0_cycles/L281_degree2_window_engine/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L281_degree2_window_engine/evidence

[[theory/g0_cycles/L281_degree2_window_engine/_index|..]]

[[theory/g0_cycles/L281_degree2_window_engine/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic (exact arithmetic, built on the shared
`tools` harness). Default run ~7 s (all six templates, both signs,
w up to ~2^180, ~400k checks); `--quick` ~1 s (K = 2 templates,
reduced grid). Exit 0 iff every check passes.
