---
name: theory/wall/foundations/L289_exact_mahler_data/evidence
desc: |
  Machine evidence for L289: the parity and C-step closed forms
  with exact valuations against finite differences, the cylinder
  generating functions with the level-m valuation bound and exact
  attainment counts (199/148/145/140 for m = 1..4), the operator
  band and composition identity on parity and level-2 data, the
  two-branch binomial transforms, and the window-growth formula.
tags: []
sources: []
created: 2026-07-23T21:15:54Z
updated: 2026-10-07T23:42:19Z
---

# theory/wall/foundations/L289_exact_mahler_data/evidence

[[theory/wall/foundations/L289_exact_mahler_data/_index|..]]

[[theory/wall/foundations/L289_exact_mahler_data/evidence/main.py|main.py]]: ...

[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/_index|verify/]]: Independent verification records for L289: refutation_review/
holds the fresh-context refutation-charge whole-claim review as of
2026-09-18 (verdict refutation-failed, grade PASS: the tier-1
acceptance of the statement as it stood then); refutation_review_2/
holds the fresh blind review of the statement frozen on 2026-10-07
(verdict refuted-as-stated, grade PASS, no tier asserted), the
record that governs the card's tier 0.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.15 s, full ~0.4 s) checks, in order: the parity closed
form c_k = (-1)^(k-1) 2^(k-1) with v_2(c_k) = k - 1 exactly, k <= 60;
the C-step closed form c_1 = 4, c_k = (-1)^(k-1) 2^(k-3) (5k + 4)
with its exact valuation law and slope-1 attainment at every odd k;
the cylinder generating function against finite differences for
every residue at levels m <= 4 (quick: m <= 2) out to k = 200, the
valuation bound v_2(c_k) >= ceil((k - 2^m + 1)/2^(m-1)), and the
exact equality-attainment counts 199, 148, 145, 140 (>= 140 of the
first 200 r = 0 coefficients: the slope is not better than
1/2^(m-1) on that range); the m = 1, r = 1 anchor against the
parity form; the operator band U_(k,m) = 0 for 3k+1 < m <= 3k+20 at
k <= 40 (quick: 20) and the composition identity c(f o C) = U c(f)
for parity and all four level-2 cylinders; the two binomial
transforms of (4d) for y <= 40, m <= 12; and the window-growth
formula g^n(K) = 3^n K + (3^n - 1)/2.
