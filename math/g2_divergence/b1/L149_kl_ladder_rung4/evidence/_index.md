---
name: g2_divergence/b1/L149_kl_ladder_rung4/evidence
desc: |
  Machine evidence for L149: 54 term-table rows re-derived and
  checked against real ray elements, own certified weights (integer
  root orders 64/2048, tightness asserted), all 54 certificate
  inequalities and c_4 in exact rationals, frontier control (42/64
  must and does fail), D4 lift-image exactness on the real C-map,
  quarter-integer recursion control (s <= 21 coverage documented),
  cousin wiring identity, end-to-end floor; ground truth and
  untruncated Perron behind --full.
tags: []
sources: []
created: 2026-07-23T21:29:10Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L149_kl_ladder_rung4/evidence

[[g2_divergence/b1/L149_kl_ladder_rung4/_index|..]]

[[g2_divergence/b1/L149_kl_ladder_rung4/evidence/main.py|main.py]]: The single
evidence program (quick ~20 s, full ~40 s): exact integer/rational arithmetic
only; see its docstring for the twelve check groups.

[[g2_divergence/b1/L149_kl_ladder_rung4/evidence/verify/_index|verify/]]:
Second-route check for L149, preserved from the fresh-context adversarial
verification round: parses every pinned constant from _proof.md text, re-derives
all 54 term tables from scratch, verifies the PINNED weights (integer-sound,
within 1e-9 of target), recomputes all 54 margins exactly, re-certifies both c_4
arms with tightness, and adds sup-weight frontier certification (both filed
frontier failures genuine at certified UPPER-bound weights). Exit 0 = all checks
green.

***

Two things a verifier should know beyond the docstring. First, the
tight-weight guard inherited from the k = 3 rung applies here at
root order Q = 2048: the sound closed-form s = 1 bound 1 - 41/2048
under-weights the advanced term by ~6.2e-3, which exceeds every
certificate margin (the worst is ~2.6e-3 at m = 79) -- the script
derives a near-maximal denominator-2^48 weight and asserts both its
soundness and its tightness, so a regression to a sloppy weight
fails loudly. Second, the recursion control's coverage is
asymmetric by necessity (_proof.md Remark 2): quarter-integer
heights reach activation thresholds only for shifts s <= 21 of
smax = 54 (deep spots push boxes to 2^21 w under full mode); the
s > 21 rows are covered structurally by the window checks on the
real map and by Lemma F's shift-uniformity, and the docstring
states this rather than overclaiming.
