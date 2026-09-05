---
name: library/krasikov_lagarias_2003_bounds_difference_inequalities
desc: |
  Krasikov-Lagarias (2003): the x^0.84 density lower bound from systems of
  difference inequalities -- the strongest unconditional bound of its kind.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T01:00:21Z
---

# library/krasikov_lagarias_2003_bounds_difference_inequalities

[[library/_index|..]]

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|krasikov_lagarias_2003_bounds_difference_inequalities.pdf]]: ...

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|theorem_6_1]]: Krasikov-Lagarias Theorem 6.1: every positive target not divisible by three
has at least x^0.84 shortcut-map predecessors below x for all sufficiently
large x. The target-dependent threshold is unspecified; the statement is
checked, and the published proof is not verified here.

***

## Source

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|krasikov_lagarias_2003_bounds_difference_inequalities.pdf]] is the canonical source.

## Digest and reading status

Ilia Krasikov and Jeffrey C. Lagarias, *Bounds for the 3x+1 Problem using
Difference Inequalities*, arXiv:math/0205002v1 (2002; published Acta Arith. 109
(2003) 237-258; 21 pp.). Sets up systems of difference inequalities for the
occupancy of congruence classes under backward iteration and derives the density
lower bound: the count of integers below x whose orbit reaches 1 is at least
x^0.84 for all sufficiently large x -- the strongest unconditional bound of its
kind. Consumed statement-grade by
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's asymptotic size floor,
which imports Theorem 6.1 through a three-step bridge to the T-successor target
and flags the numeric-LP provenance of the k = 11 constants]]; discharging that
flag in exact arithmetic is
[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|the
open exact_lp_certification door]], whose feasible point and Table 2 constants
this paper is the printed source for. The ladder rungs
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149 pin their
untruncated-supremum identities to Table 2's gamma_k values to all printed
decimals]].

Read status: claims checked — Theorem 6.1 (pi_a(x) >= x^0.84 for each positive a with 3 not dividing a, for all sufficiently large x, threshold unspecified), Theorem 2.2's scale-free form (phi_k^m(y) >= (c_k^m / (4 max c_k^m)) lambda^y with the infimum over non-cycle targets and the LP constraint c_k^m >= 1) and the Table 2 k = 11 row (lambda = 1.7922310, C_max = 98.4009647, attributed to D. Applegate's numeric computation) read against the primary text with hypotheses discharged line by line in L83's _proof.md, and re-read verbatim by L83's fresh-context refutation campaign in its literature-interface audit (tier 1); L148/L149 pin Table 2's gamma_k digits as consistency data only. Proofs not verified: L83 does not re-prove Theorems 6.1/2.2, and the k = 11 LP feasibility is consumed at numeric-LP grade behind the open exact_lp_certification door.
