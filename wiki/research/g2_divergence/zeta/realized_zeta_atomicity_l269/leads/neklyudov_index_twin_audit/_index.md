---
name: research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit
desc: |
  Open source audit of Neklyudov's Hardy-space cycle-index bound.
  The author-recorded L1130 construction proves an infinite fixed
  space and nonclosed range for the identity difference, ruling
  out a finite Fredholm index. The whole-paper sign-covariance
  audit remains open; no source theorem is independently verified.
tags: []
sources:
  - https://arxiv.org/abs/2106.11859
research_state: ready
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-12-05T07:12:17Z
---

# research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit

[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/_index|..]]

***

**Status: source audit open; finite Fredholm supplier ruled out at author standing.**

A published quantitative claim adjacent to G0 is carded in the corpus
library unaudited: Neklyudov (arXiv:2106.11859; Results Math. 79:140,
2024;
[[../library/neklyudov_2021_functional_analysis_collatz/_index|the Neklyudov 2021 card]]) associates a composition/transfer operator T to the map on the Hardy
space H^2(D) and asserts that the index of Id - T upper-bounds the
number of cycles (Theorem 4.4, page 7 of the v9: the number of
cycles, the trivial one included, is at most the index of Id - T; the
print writes "index" and does not show that Id - T is Fredholm).
The 1994 half of a co-attribution to
[[../library/berg_meinardus_1994_functional_equations/_index|Berg-Meinardus (1994/95)]]
fails: the 1994 print, claims checked, has no
Hardy space, no composition or transfer operator, no Fredholm index
and no bound on the number of cycles -- its only operator is the
cube-root mean H_3 of its page 6, and its results are the
generating-function and functional-equation reformulations; Neklyudov
credits it with the adjoint F = T^* of Neklyudov's Definition 4.1 (page 6),
whose fixed-point equation is its (29), not with the bound. The 1995
half fails the same way:
[[../library/berg_meinardus_1995_collatz_functional_equations/_index|the Rostock paper]],
read whole and claims checked, reports the 1994 results and has no
Hardy space, no Fredholm index and no statement about cycles;
[[../library/berg_meinardus_1995_collatz_functional_equations/operator_t|its one named operator, the T of its page 15]],
is the odd-branch term of F and not a transfer operator, and
[[../library/berg_meinardus_1995_collatz_functional_equations/theorem_3|its new Theorem 3]]
says only that every entire solution of the fixed-point equation,
[[../library/berg_meinardus_1995_collatz_functional_equations/conjecture_3|its (18)]],
is constant. Neklyudov's reference list has the 1994 paper and not
the 1995 one.
Cycle-count finiteness is open. The finite-index interpretation fails
by the construction below; the scope and meaning of the published
claim still deserve a corpus-grade audit. The twin supplies an
acceptance test for any proposed finite bound: a sound reading
must output at least 3 on 3n - 1 (the cycle classes of 1; 5, 7, 10;
17, 25, ...). If the mechanism cannot see the difference, the bound is
vacuous and gets recorded as such.

**What an author-recorded reading already finds.** A page-level pass
through the PDF finds the paper's quantitative skeleton --
expansiveness, the norm estimates, the cokernel computation, the
sqrt-2 bound -- identical under the sign flip, with the index never
computed a priori: the H^2 instrument re-encodes rather than prices
the sign. That reading is author-recorded only, and it is exactly what
the fresh-context audit below must confirm or break. No source theorem
is consumed as a premise of the construction below.

**Exact obstruction to a finite index.**
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
constructs infinitely many independent fixed vectors on the Hardy
coefficient space, all supported on integers that reach the trivial
cycle. It also proves that `Id - T` has nonclosed range. The argument
is self-contained and author-recorded at tier 0, not an independent
audit of this paper. Thus the uncomputed quantity cannot be a finite
Fredholm index. If the source's formal dimension difference is read
with an infinite value, it supplies no finite cycle bound. This does
not refute that vacuous interpretation or the paper's other results.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support cycle argument]]
records why summability and positivity repairs still leave L526 open.

**Placement.** Filed beside
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|the
operator-Fredholm promotion door]], which already carries the
Berg-Meinardus functional-equation verdict (closed as a re-encoding of
the window-landing quantity) but no audit of this paper's index bound.
The index-theorem entry on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|L526's
unexplored-leads door]] records the K_*(O_2) = 0 risk for a
Cuntz-frame index design -- a different object from this audit.

**Upgrade condition.** Independently examine L1130 before relying on
its full obstruction as an audited result. The broader source task
remains a lemma-by-lemma sign-covariance audit against the print,
recording which lemma first breaks covariance, if any, and the precise
meaning of the index claim. Any replacement finite bound must pass the
`>=3` twin test and identify an operator or space outside L1130's
hypotheses. Repeating a finite-index computation on the unchanged
Hardy operator is not a live repair.
