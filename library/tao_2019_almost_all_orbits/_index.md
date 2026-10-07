---
name: tao_2019_almost_all_orbits
title: "Tao (2019): Almost All Orbits of the Collatz Map Attain Almost Bounded Values"
desc: |
  Tao (2019): almost all Collatz orbits attain almost bounded values in
  logarithmic density, via fine-scale equidistribution of the Syracuse random
  variables mod 3^n.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-10-07T19:43:11Z
---

# Tao (2019): Almost All Orbits of the Collatz Map Attain Almost Bounded Values

[[_index|..]]

[[tao_2019_almost_all_orbits/character_sum_scope|character_sum_scope]]: Scope of Tao's primitive-frequency character bound and fine-scale mixing,
separated from the corpus's class variables and unresolved imports.

[[tao_2019_almost_all_orbits/evidence/_index|evidence/]]: Exact inputs and scoped assessments for the held Tao source.

[[tao_2019_almost_all_orbits/lemma_1_12|lemma_1_12]]: Tao Lemma 1.12: exact finite recursion for the Syracuse random-variable distribution, including depth zero.

[[tao_2019_almost_all_orbits/proposition_1_14|proposition_1_14]]: Tao Proposition 1.14: fine-scale oscillation of Syracuse offsets, with the source total-variation convention.

[[tao_2019_almost_all_orbits/proposition_1_17|proposition_1_17]]: Tao Proposition 1.17: characteristic-function decay at primitive frequencies, uniform in depth and frequency.

[[tao_2019_almost_all_orbits/remark_1_18|remark_1_18]]: Tao Remark 1.18: the stated relation between primitive character decay and fine-scale oscillation.

[[tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|tao_2019_almost_all_orbits.pdf]]: ...

[[tao_2019_almost_all_orbits/theorem_1_3|theorem_1_3]]: Tao Theorem 1.3: logarithmic-density-one almost bounded minima, with the original Col convention.

***

## Source

[[tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|tao_2019_almost_all_orbits.pdf]] is the canonical source.

The held object is the 58-page arXiv:1909.03562v7 PDF, whose first
page is stamped **16 July 2026**. Its filename is preserved. Held as
[tao_2019_almost_all_orbits.pdf](tao_2019_almost_all_orbits.pdf): 1,774,306
bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1909.03562), every other right reserved. The version-specific primary
reference is [arXiv:1909.03562v7](https://arxiv.org/abs/1909.03562v7). The
publication citation below is bibliographic context: the held object is the
arXiv version, and agreement with the 2022 publisher edition has not been
checked. The folder's 2019 date does not date this version.

The selected statement-and-definition pages are printed pages 1–6 and 9–14,
which are also file pages 1–6 and 9–14 (one-based). Their page images support
the canonical statements and definitions listed below; the result pages
specify the exact checked clauses. This is not whole-paper coverage.

| Material | Printed / file pages |
| --- | --- |
| Title, author, v7 stamp; Col and Col_min, including time zero | 1 / 1 |
| Definition 1.2: logarithmic sampling and density | 2 / 2 |
| Theorem 1.3; the shortcut map Col_2 convention | 3 / 3 |
| Syracuse map, affine map Aff_a and valuation conventions | 4 / 4 |
| Offset map F_n, (1.5); summation notation, (1.6) | 5 / 5 |
| Definition 1.7, iid tuples and equality in distribution | 5–6 / 5–6 |
| Total variation convention, (1.9), and uniform sampling | 6 / 6 |
| Modular reduction and Syracuse random variable, (1.22) | 9 / 9 |
| Lemma 1.12: recursive distribution formula | 10 / 10 |
| Proposition 1.14 and oscillation definition, (1.26)–(1.27) | 11 / 11 |
| Fine-scale interpretation; Proposition 1.17 and Remark 1.18 | 12 / 12 |
| Proposition 1.17 proof pointer; asymptotic notation | 13–14 / 13–14 |

Other statements and proof text sharing these pages are not thereby checked.
No source or consumer proof has been verified by this statement inventory.

## Canonical results

The [character-sum scope map](character_sum_scope.md) distinguishes these
source statements from class-variable imports and records the exact roles
of the named consumers, including the unsupported inhomogeneous-offset use.

- [Theorem 1.3](theorem_1_3.md) records the headline with its Col,
  orbit-minimum and logarithmic-density definitions.
- [Proposition 1.17](proposition_1_17.md) records the characteristic-function
  bound, its primitive-frequency domain and uniformity, and the source's
  offset and probability conventions.
- [Proposition 1.14](proposition_1_14.md) records fine-scale oscillation and
  the source's full-sum total-variation convention.
- [Lemma 1.12](lemma_1_12.md) records the finite distribution recursion,
  including the depth-zero input.
- [Remark 1.18](remark_1_18.md) records the source's converse inequality
  and equivalence assertion, with the scale-zero boundary distinguished
  from Proposition 1.14's stated range.

## Digest and reading status

Terence Tao, *Almost All Orbits of the Collatz Map Attain Almost Bounded
Values*, arXiv:1909.03562v7 (16 July 2026; publication citation: Forum Math.
Pi 10 (2022) e12; held version 58 pp.). For the Collatz map Col on the
positive integers (3N+1 at odd N, N/2 at even N, distinct from the corpus's
T and Syr), Theorem 1.3 (printed/file page 3) states Col_min(N) < f(N)
for almost all N in logarithmic density, for any real-valued f tending to
infinity. The source presents fine-scale equidistribution of the
Syracuse random variables mod 3^n via characteristic-function decay as
part of the proof mechanism (pages 11–12); those proof steps have not
been audited here. Consumed statement-grade by
[[../wiki/theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437's boundary theorem, whose
witness clauses cite the almost-bounded-values theorem as their sole
statement-grade external input]]; the Tao-grade interface is minted against this
paper in [[../wiki/theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433's axioms
Ax4/Ax5]], and [[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434 matches
the mechanism inventory object by object]], holding character-sum decay as an
abstract import whose exact quantifiers
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|the
character_sum_import door mandates pinning from this paper]] before any
load-bearing use. On the wall, [[../wiki/theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302
classifies a self-contained reconstruction of the paper's mechanism behind a
source fence]] -- stale verification, not refuted: the verification on record
was graded against a statement whose residue clause consumed refuted-as-stated
L249, and with its supply repointed onto L571 the row may not be newly cited
until a fresh whole-row verification is graded; cited from memory, the
line-by-line audit that would retire the fence deliberately not claimed; this
holding is what that audit would read -- with
[[../wiki/research/wall/wallb/d4_d5/tao_mechanism_l302/doors/sigma_variant_refinement/_index|the
open sigma_variant_refinement door]] on the exceptional-set structure.
Prospective beyond that:
[[../wiki/theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435's compliance table]]
needs character decay for inhomogeneous offset-word functionals that the cited
import does not cover, and
[[../wiki/research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|L492's
reopened spectral program]] prices Tao-adjacent character-sum contraction
without citing the paper. The natural-density and uniform-clock strengthening
of this conclusion is carded at
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
(claims checked; proof not verified): for every f tending to infinity, natural
density one of positive N have Col^m(N) < f(N) for some m <= C_Coll log N with
C_Coll = 1509503/(5000 log 2) < 436; the paper reuses Tao's first-passage
architecture and is consumed by no corpus page.

Read status: **claims checked; proofs not verified** for Theorem 1.3,
Propositions 1.14 and 1.17, Lemma 1.12, and the displayed inequality and
equivalence assertion of Remark 1.18, with the definitions and coverage
specified on their canonical pages. The statements were compared clause by
clause with the held v7 page images: quantifiers, domains, maps, time,
probability laws, modular arithmetic, constants and boundary ranges. These
are author comparisons, not independent acceptance. Other statements,
incidental proof text and the 2022 publisher edition are not covered.

Theorem 1.3 is consumed statement-grade by L437 (Step 3 of
(alpha-3)); L433's Ax4/Ax5 and L434's inventory model the mechanism from a
survey-grade account. The linked L437 passages identify the source's Col
convention; this inventory does not audit their convention or model bridges.
L302's reconstruction remains behind its source fence and its stale
verification is unchanged. The headline_decay_pin lead names
Proposition 1.17, Proposition 1.14, Remark 1.18 and Lemma 1.12 as literature
context, and the character_sum_import door records the source pin, while
class-object matching and adoption remain separate obligations.
The source-use updates confer no independent verification.
No source proof, class transfer or inhomogeneous offset-word estimate is
verified here; no claim tier or L302 fence is changed.

## Scoped independent source-fidelity reading

A separate [[tao_2019_almost_all_orbits/evidence/verify/source_statements/_index|source-fidelity record with exact inputs and clause boundaries]]
reports PASS — refutation-failed for the selected literal Tao statements,
necessary explicit definitions and source-versus-class qualifications as of
2026-09-11. The earlier author reading records above remain historical. This
filing paragraph and generated navigation are outside that reviewed subject. No
source or consumer proof, class identification, import, application, transfer,
dependency standing or tier is verified; the existing source fences and
unresolved uses remain.
