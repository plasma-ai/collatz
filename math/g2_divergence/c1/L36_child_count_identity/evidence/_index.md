---
name: g2_divergence/c1/L36_child_count_identity/evidence
desc: |
  Machine evidence for L36: floor formula and class-resolved counts
  vs brute force on boundary cutoffs both signs, level-up
  determination with the uniform sharpness witness, constructed full
  windows, the K <= 4 closure witnesses, the scale-split witnesses
  (including the cousin triple), and the tree-level composition
  census with class split.
tags: []
sources: []
created: 2026-07-23T20:18:47Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/c1/L36_child_count_identity/evidence

[[g2_divergence/c1/L36_child_count_identity/_index|..]]

[[g2_divergence/c1/L36_child_count_identity/evidence/main.py|main.py]]: Exact
integer checks of the floor formula (I) and class-resolved identity
(II) against brute enumeration on adversarial boundary cutoffs, both
signs; the level-up determination of (eps, c_0) with its uniform
sharpness witness; constructed r = 0 full windows; the (IV)(a) and
(IV)(b) closure and scale-split witnesses including the cousin
triple; and the composition census over the odd tree above 1 (node
count and class split mod 3, to 10^4 quick / 10^5 full).

[[g2_divergence/c1/L36_child_count_identity/evidence/verify/_index|verify/]]:
Second-route check for L36, preserved from the fresh-context adversarial
verification round: class vectors recomputed via a discrete-log position table
instead of the r-step walk, r-edge engineered cutoffs at h <= 6 with u up to
10^50 both signs, u = 1 / T = 0 / T = 1 / cousin-h = 3 boundary probes, and the
(IV)(a) partner mechanism pushed to K = 5..8. Exit 0 = all checks green.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.2 s) checks: (I) and (II) against brute
enumeration on cutoffs straddling every small child boundary, for
3n+1 (h <= 3) and 3n-1 (h <= 2); the level-up determination of
(eps, c_0) by u mod 3^{h+1} exhaustively at h = 1, 2, with the
uniform witness u + 2*3^h shifting v_0 by exact 3-valuation h - 1
(h <= 7) and the concrete pair v_0(5) = 3 vs v_0(11) = 7;
constructed r = 0 cutoffs giving exactly q per class (h <= 3); the
(IV)(a) witnesses (5, 11, 13) and (5, 23/59/167, 13); the (IV)(b)
witness (101, 119, 805) in full plus a deterministic scan for five
more and the cousin split 4 vs 3 on the same triple; and the
composition census -- BFS of the odd tree above 1 (self-loop
excluded, 3-multiple leaves) vs the summed floor formula, node count
and class split mod 3, to 10^4 quick / 10^5 full.
