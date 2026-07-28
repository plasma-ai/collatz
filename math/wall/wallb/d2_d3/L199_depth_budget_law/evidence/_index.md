---
name: wall/wallb/d2_d3/L199_depth_budget_law/evidence
desc: |
  Machine evidence for L199: exhaustive bijection instances at three
  (k, d) pairs, the budget boundary swept across k + d in
  {n-2, ..., n+2} at n in {10, 12}, the anchor-class boundary case
  with its unbounded-excess mod 2^(n+e) variant, the exact c = 1
  horizon window, and the full sporadic census at n in {16, 18, 20}
  with the n = 18 histogram pinned. Exact arithmetic; full 0.8 s,
  --quick 0.3 s (drops n = 20).
tags: []
sources: []
created: 2026-07-24T03:17:10Z
updated: 2026-07-27T14:30:20Z
---

# wall/wallb/d2_d3/L199_depth_budget_law/evidence

[[wall/wallb/d2_d3/L199_depth_budget_law/_index|..]]

[[wall/wallb/d2_d3/L199_depth_budget_law/evidence/main.py|main.py]]: Exhaustive
exact-arithmetic checks of the bijection lemma at (k, d) in {(6, 4), (10, 6),
(12, 4)}, the budget boundary k + d <= n - 1 across moduli spanning it, the
anchor-class boundary counterexample with its unbounded-excess variant, the
zero-depth-budget horizon under s1, and the sporadic endpoint-depth census at n
in {16, 18, 20}. Full 0.8 s (17 checks); `--quick` 0.3 s (drops the n = 20
census).

[[wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/_index|verify/]]: Adopted keeper harness from the fresh-context whole-row
verification of L199 (charged to refute; verdict refutation-failed,
contract met — the tier-1 pass): explicit inverse construction of
the word/endpoint bijection, closed-form budget-floor counting, the
anchor family at every orbit step, exhaustive depth-forcing attack
over every coarser modulus, and a word-side DFS census reproducing
every pinned count against the author's start-side route. Exit 0 =
all legs green.

***

Runtimes measured on the committed driver: full 0.8 s (17 checks),
--quick 0.3 s (16 checks; drops the n = 20 census). Exit 0 = green;
exact arithmetic throughout, no floats on any claim-bearing path.
