---
name: library/tao_2019_almost_all_orbits
desc: |
  Tao (2019): almost all Collatz orbits attain almost bounded values in
  logarithmic density, via fine-scale equidistribution of the Syracuse random
  variables mod 3^n.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/tao_2019_almost_all_orbits

[[library/_index|..]]

[[library/tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|tao_2019_almost_all_orbits.pdf]]: ...

***

## Source

[[library/tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|tao_2019_almost_all_orbits.pdf]] is the canonical source.

## Digest and reading status

Terence Tao, *Almost All Orbits of the Collatz Map Attain Almost Bounded
Values*, arXiv:1909.03562v7 (2019; published Forum Math. Pi 10 (2022) e12; 58
pp.). For the Collatz map Col on the positive integers (3N+1 at odd N, N/2 at
even N — a convention distinct from the corpus's T and Syr; pin before quoting),
shows Col_min(N) <= f(N) for almost all N in logarithmic density, for any f
tending to infinity. The proof establishes fine-scale equidistribution of the
Syracuse random variables mod 3^n via Fourier-analytic character-sum decay
estimates. Consumed statement-grade by
[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437's boundary theorem, whose
witness clauses cite the almost-bounded-values theorem as their sole
statement-grade external input]]; the Tao-grade interface is minted against this
paper in [[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433's axioms
Ax4/Ax5]], and [[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434 matches
the mechanism inventory object by object]], holding character-sum decay as an
abstract import whose exact quantifiers
[[research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|the
character_sum_import door mandates pinning from this paper]] before any
load-bearing use. On the wall, [[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302
classifies a self-contained reconstruction of the paper's mechanism behind a
source fence]] -- stale verification, not refuted: its terminal residue clause
consumes refuted-as-stated L249, so the row warrants nothing until re-verified;
cited from memory, the line-by-line audit that would retire the fence
deliberately not claimed; this holding is what that audit would read -- with
[[research/wall/wallb/d4_d5/tao_mechanism_l302/doors/sigma_variant_refinement/_index|the
open sigma_variant_refinement door]] on the exceptional-set structure.
Prospective beyond that:
[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435's compliance table]]
needs character decay for inhomogeneous offset-word functionals that the cited
import does not cover, and
[[research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|L492's
reopened spectral program]] prices Tao-adjacent character-sum contraction
without citing the paper. The natural-density and uniform-clock strengthening
of this conclusion is carded at
[[library/mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
(claims checked; proof not verified): for every f tending to infinity, natural
density one of positive N have Col^m(N) < f(N) for some m <= C_Coll log N with
C_Coll = 1509503/(5000 log 2) < 436; the paper reuses Tao's first-passage
architecture and is consumed by no corpus page.

Read status: unread — the consumed statement is the almost-bounded-values theorem (Col_min(N) < f(N) for almost all N in logarithmic density, for any f tending to infinity), consumed statement-grade by L437 (Step 3 of (alpha-3)) and minted into L433's Ax4/Ax5 and L434's inventory from the arXiv citation and a survey-grade inventory, never read against the held text: L437's convention bridge covers "whichever of the three standard conventions" the theorem carries rather than pinning the paper's, no consuming page or verify record cites a theorem number or page, and L302's reconstruction is cited from memory behind its source fence. L434's headline_decay_pin lead reads Proposition 1.17, Proposition 1.14, Remark 1.18 and Lemma 1.12 against the paper, but as tier-0 context consumed by nothing while the character_sum_import door's pin stays unrecorded. Proofs not verified.
