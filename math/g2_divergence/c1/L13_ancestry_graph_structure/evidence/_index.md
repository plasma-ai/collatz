---
name: g2_divergence/c1/L13_ancestry_graph_structure/evidence
desc: |
  Machine evidence for L13: the {1,4,2} cycle and unique tree entry
  at 8 (with a convergent-orbit corroboration sweep), exact
  ray-equality and ancestor-count checks above 3-multiples by
  backward BFS, the orbit of 3, and the cousin blocks (verbatim ray
  equality under 3n-1; the Cm-cycles through 1, 5, 17).
tags: []
sources: []
created: 2026-07-23T20:10:24Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/c1/L13_ancestry_graph_structure/evidence

[[g2_divergence/c1/L13_ancestry_graph_structure/_index|..]]

[[g2_divergence/c1/L13_ancestry_graph_structure/evidence/main.py|main.py]]:
Exact-integer checks: the 3-cycle 1 -> 4 -> 2 with 8 as the unique non-cycle
entry, ray equality above multiples of 3 by backward BFS with the exact
floor(log2(x/m)) + 1 ancestor count, the orbit of 3 verbatim, and the 3n - 1
cousin block: ray equality holds verbatim while the cycle facts break (periods
2, 5, 18). ~0.1 s quick, ~2 s full.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~2 s) checks: the 3-cycle 1 -> 4 -> 2 -> 1 with
exact period 3; pred(1)/pred(2)/pred(4) from the L12 closed form (the
unique non-cycle entry is 8 at the node 4) plus a sweep confirming
every convergent n up to the bound outside {1, 2, 4} passes through 8;
ray equality above every 3-multiple m below the sample bound (backward
BFS = doubling ray, ancestor count = floor(log2(x/m)) + 1 at several
cutoffs); the orbit of 3 verbatim; and the cousin blocks -- the same
ray checks under Cm (3n-1), plus the explicit Cm-cycles through 1
(period 2), 5 (period 5), and 17 (period 18) that break the (a)/(d)
analogues and localize the sign.
