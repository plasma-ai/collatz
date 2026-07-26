---
name: g2_divergence/b1/L148_kl_ladder_rung3/evidence
desc: |
  Machine evidence for L148: eighteen term-table rows re-derived
  from the map, own certified weights (tight integer-verified s = 1
  weight at root order 8192), all eighteen certificate inequalities
  and the c_3 certification in exact rationals, the frontier
  (150/256 and 933/1600 must and do fail), the 3n-1 mirror with
  bit-identical margins, Lemma D3 against real ray elements,
  the quarter-integer-height recursion control
  (0 violations), and the end-to-end floor at real-x resolution.
tags: []
sources: []
created: 2026-07-23T21:05:21Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L148_kl_ladder_rung3/evidence

[[g2_divergence/b1/L148_kl_ladder_rung3/_index|..]]

[[g2_divergence/b1/L148_kl_ladder_rung3/evidence/main.py|main.py]]: The single
evidence program (quick ~17 s, full ~2 min): exact integer/rational arithmetic
only; see its docstring for the twelve check groups.

[[g2_divergence/b1/L148_kl_ladder_rung3/evidence/verify/_index|verify/]]:
Second-route check for L148, preserved from the fresh-context adversarial
verification round: two-sided rational weight enclosures at width 2^-48 over
term tables re-derived from real ray integers, certificate margins bounded on
both sides, and sup-weight frontier certification (150/256 fails all 18 classes,
933/1600 fails 8 of 18). Exit 0 = all checks green.

***

The load-bearing subtlety this evidence discovered and now guards:
at this rung the s = 1 weight (root order Q = 8192) must be TIGHT --
the sound closed-form bound 1 - 149/8192 under-weights the advanced
term by ~5.7e-3, which exceeds every k0 = 1 class margin and flips
six of the eighteen certificate inequalities. The script derives a
near-maximal denominator-2^48 weight (float-seeded, then verified by
the pure integer inequality) and asserts BOTH its soundness and its
tightness, so a regression to a sloppy weight fails loudly rather
than silently weakening the frontier controls.
