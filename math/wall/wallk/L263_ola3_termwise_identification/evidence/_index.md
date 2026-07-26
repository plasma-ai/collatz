---
name: wall/wallk/L263_ola3_termwise_identification/evidence
desc: |
  Machine evidence for L263: the three menu closed forms as exact
  polynomial identities to degree 195, the termwise-minimum letter
  table to n = 66 with the per-triple survivor table, the
  both-orientation channel closed forms on all 1554 formal words of
  depth <= 4, the menu/placement-gap bijection counts by
  independent methods, and the five certified bracket comparisons
  at precision 2^-160.
tags: []
sources: []
created: 2026-07-23T22:27:09Z
updated: 2026-07-23T22:27:09Z
---

# wall/wallk/L263_ola3_termwise_identification/evidence

[[wall/wallk/L263_ola3_termwise_identification/_index|..]]

[[wall/wallk/L263_ola3_termwise_identification/evidence/main.py|main.py]]:
Exact truncated-polynomial menu identities, kill-smallest as the
termwise minimum, the channel closed forms, the menu/placement-gap
bijection by independent counts, and the certified 2^-160 brackets
pinning theta* in (407/1024, 408/1024).

***

`main.py` (shared tools harness, exact integer and rational
arithmetic, deterministic, exit 0 = green; ~0.9 s in both modes,
`--quick` reducing only the word exhibit to depth <= 3) checks, in
order: the closed forms (1 - z^6) f_ks = z^4 + z^6,
(1 - z^6) f_k4 = z^2 + z^6, (1 - z^6) f_k6 = z^2 + z^4 as exact
truncated polynomial identities to degree < 195 over the
2-of-3-filtered menus to letter 200; kill-smallest = termwise
minimum at every n <= 66 with the per-triple survivor table; the
append recursion against both closed-form orientations on all 1554
formal words of depth <= 4 (258 at quick); the menu/placement-gap
bijection counts (word DP vs placement DFS, depth <= 4, E <= 40,
exhaustive); and the certified bracket -- M_ks(407/1024) > 1,
M_ks(51/128) < 1 (theta* one 1/1024-step wide), M_k4 and M_k6 > 1
at 51/128 and at 27/64, all via integer-interval brackets of
width 2^-160 with verdicts only on interval separation. Nothing is
written to `output/`.
