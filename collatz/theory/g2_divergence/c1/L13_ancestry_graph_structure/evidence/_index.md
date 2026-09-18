---
name: theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence
desc: |
  Machine evidence for L13: the {1,4,2} cycle and unique tree entry
  at 8 (with a convergent-orbit corroboration sweep), exact
  ray-equality and ancestor-count checks above 3-multiples by
  backward BFS, the orbit of 3, and the cousin blocks (verbatim ray
  equality under 3n-1; the Cm-cycles through 1, 5, 17).
tags: []
sources: []
created: 2026-07-23T20:10:24Z
updated: 2026-09-18T13:40:00Z
---

# theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|..]]

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/_index|verify/]]: Independent verification records for L13: refutation_review_c4f6a0b77/
holds the fresh-context refutation-charge whole-claim review at subject
revision c4f6a0b77 -- the reviewer's report (verdict refutation-failed on
the whole statement) with its forward-orbit leg and five planted controls,
and the grade (PASS; the tier-1 acceptance in force from its filing) with
the grader's third route -- the record the card's tier 1 cites.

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
analogs and localize the sign.
