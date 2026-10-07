---
name: research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit
desc: |
  Open lead: the published operator-index bound on cycle count
  (Neklyudov's Theorem 4.4, in-library: the index of Id - T on the
  Hardy space; T's adjoint is the operator of a Berg-Meinardus
  functional equation, whose 1994 print has no such bound) sits
  unaudited -- cycle finiteness is open, so the claim is
  conditional, non-effective, or gapped. The twin calibrates the
  audit: any sound reading must output at least 3 on 3n-1; a
  mechanism blind to the difference is vacuous and gets recorded as
  such. An author-recorded reading finds the paper's quantitative
  skeleton sign-covariant throughout, the index never computed a
  priori.
tags: []
sources:
  - https://arxiv.org/abs/2106.11859
research_state: ready
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T22:34:07Z
---

# research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit

[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/_index|..]]

***

**Status: open.**

A published quantitative claim adjacent to G0 sits in the corpus
library unaudited: Neklyudov (arXiv:2106.11859; Results Math. 79:140,
2024; [[../library/neklyudov_2021_functional_analysis_collatz/_index|PDF held on the Neklyudov 2021 card]])
associates a composition/transfer operator T to the map on the Hardy
space H^2(D) and asserts that the index of Id - T upper-bounds the
number of cycles (Theorem 4.4, page 7 of the held v9: the number of
cycles, the trivial one included, is at most the index of Id - T; the
print writes "index" and does not show that Id - T is Fredholm).
The 1994 half of a co-attribution to
[[../library/berg_meinardus_1994_functional_equations/_index|Berg-Meinardus (1994/95)]]
fails: the held 1994 print, claims checked, has no
Hardy space, no composition or transfer operator, no Fredholm index
and no bound on the number of cycles -- its only operator is the
cube-root mean H_3 of its page 6, and its results are the
generating-function and functional-equation reformulations; Neklyudov
credits it with the adjoint F = T^* of his Definition 4.1 (page 6),
whose fixed-point equation is its (29), not with the bound. The 1995
paper is not held, so that half of the attribution is unchecked
(attribution corrected 2026-10-07). Cycle-count finiteness is
open, so the published claim is
conditional, non-effective, or gapped -- it deserves a corpus-grade
audit, and the twin supplies the acceptance test: any sound reading
must output at least 3 on 3n - 1 (the cycle classes of 1; 5, 7, 10;
17, 25, ...). If the mechanism cannot see the difference, the bound is
vacuous and gets recorded as such.

**What an author-recorded reading already finds.** A page-level pass
through the held PDF finds the paper's quantitative skeleton --
expansiveness, the norm estimates, the cokernel computation, the
sqrt-2 bound -- identical under the sign flip, with the index never
computed a priori: the H^2 instrument re-encodes rather than prices
the sign. That reading is author-recorded only, and it is exactly what
the fresh-context audit below must confirm or break; the library
card's consumption status ("hook prospective, consumed nowhere")
stands until the audit lands, and the card gets annotated with the
verdict then.

**Placement.** Filed beside
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|the
operator-Fredholm promotion door]], which already carries the
Berg-Meinardus functional-equation verdict (closed as a re-encoding of
the window-landing quantity) but no audit of this paper's index bound.
The index-theorem entry on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|L526's
unexplored-leads door]] records the K_*(O_2) = 0 risk for a
Cuntz-frame index design -- a different object from this audit.

**Upgrade condition.** Re-run the lemma-by-lemma sign-covariance audit
fresh-context against the held PDF; record which lemma first breaks
covariance, if any; attempt to compute the index or prove its
non-computability; the >= 3 twin output is the acceptance test. Either
outcome is corpus fuel: an attack point or a recorded vacuity.
