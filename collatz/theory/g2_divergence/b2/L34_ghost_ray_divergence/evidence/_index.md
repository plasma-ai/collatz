---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence
desc: |
  Machine evidence for L34: exact-integer certification of the
  rational-power inputs ((5/4)^9 >= e^2, (9/8)^17 >= e^2,
  3^12 > 2^19), the main ray's growth and Ax1/Ax2/Ax3 budgets for
  (10, 1, 12) over sweeps of N, the u = (1, 1, 0) instance's
  (60, 1, 60) budgets end-to-end, and the u = 0^7 1^12 negative
  control -- exactly 3,689 ray points below 10^4, breaching the
  uniform budget and forcing the u-dependent repaired form of
  part (d).
tags: []
sources: []
created: 2026-07-23T20:39:18Z
updated: 2026-09-18T21:15:24Z
---

# theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|..]]

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/_index|verify/]]: Independent verification records for L34: refutation_review_4b32b39b7/
holds the fresh-context refutation-charge whole-claim review at subject
revision 4b32b39b7 -- the reviewer's report (verdict refutation-failed on
the whole statement) with its runnable leg and eight planted controls,
the grader's spot check, and the grade (PASS; the tier-1 acceptance,
under three conditions) -- the record the card's tier 1 cites.

***

One entry point. `main.py` re-runs every load-bearing computation of
the proof in exact integer arithmetic (no floats anywhere): the two
rational-power certificates against the rational bound
e <= 2.71828183, the main ray's recorded prefix, strict growth, rate
d_m >= 4 (5/4)^m and per-step Ax2 error, the part-(a) budget sweep
(ghost count <= 9 N^(1/2), Ax3 total <= 12 N^(1/2), compared in
squared form), the u = (1, 1, 0) instance (intermediates exceed block
starts, 9/8 growth, the 51 N^(1/2) + 3 and 60 N^(1/2) budgets), and
the u = 0^7 1^12 counterexample enumerated to its exact horizon --
3,689 points below 10^4 against the uniform budget's 1,000, plus its
divergence mechanics. Runtime ~0.05 s (--quick) / ~0.3 s (default);
deterministic; exit 0 iff every check passes.
