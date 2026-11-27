---
name: shaik_2026_positive_density_every_rate
title: 'Shaik (2026): positive density of Collatz convergence at every rate above 3/log(4/3)'
desc: |
  Hexagon preprint, revised draft of October 1, 2026: for every c above
  3/log(4/3), about 10.428, the starts reaching 1 within c log x ordinary
  steps have lower natural density at least one computable c_* independent
  of c, and each target y with 3 not dividing y gets an effective constant;
  its mixing coefficient C has log2 log2 log2 C below 176, against more than
  2^172 for Mazur's. Statements checked against the print; proof not
  verified here.
tags: []
sources:
- Idris Ali Shaik, Positive density of Collatz convergence at every rate above
  3/log(4/3), Hexagon preprint hexagon:2610.00523, version 1, revised source
  draft of October 1, 2026, 100 pages.
- Idris Ali Shaik, the same title, published version 1.0.0, Zenodo,
  September 21, 2026, doi:10.5281/zenodo.22871622 (not read).
license: CC-BY-4.0
created: 2026-11-02T19:52:09Z
updated: 2026-11-25T05:30:46Z
---

# Shaik (2026): positive density of Collatz convergence at every rate above 3/log(4/3)

[[_index|..]]

[[shaik_2026_positive_density_every_rate/proposition_11_4|proposition_11_4]]: The baseline root score exceeds 1/M and the density formulas exceed Mazur's
printed constant by the factors 22208/825 and 44416/825, about 53.8; the
mixing coefficient's triple base-2 logarithm is below 176, against Mazur's
above 2^172.

[[shaik_2026_positive_density_every_rate/shaik_2026_positive_density_every_rate.pdf|shaik_2026_positive_density_every_rate.pdf]]: ...

[[shaik_2026_positive_density_every_rate/theorem_i_1|theorem_i_1]]: There is a computable c_* > 0 such that for every real c > 3/log(4/3) the
starts x reaching 1 within c log x ordinary steps have lower natural density
at least c_*; the constant does not depend on c, and the endpoint clock is
open.

[[shaik_2026_positive_density_every_rate/theorem_i_2|theorem_i_2]]: For every positive y with 3 not dividing y there is an effectively defined
d_y > 0 such that, for every c > 3/log(4/3), the starts reaching y within
c log x ordinary steps have lower natural density at least d_y, whatever
the orbit does after y.

***

## Source and access

Idris Ali Shaik, *Positive density of Collatz convergence at every rate above
3/log(4/3)*, Hexagon preprint hexagon:2610.00523, version 1, 100 pages. Its
first page calls it a revised source draft of October 1, 2026, based on the
published version 1.0.0 of September 21, 2026, and prints the notice
"© 2026 Idris Ali Shaik. Licensed under CC BY 4.0." The Hexagon record
(https://hexagonmath.org/2610.00523v1, read 2026-11-02) has one version, whose
history dates the deposit October 24, 2026 while its header shows
October 26, 2026; it assigns no DOI, offers a source download, and states the
license CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), the term
recorded here. The held file is the Hexagon PDF fetched from
https://hexagonmath.org/pdf/2610.00523v1,
[shaik_2026_positive_density_every_rate.pdf](shaik_2026_positive_density_every_rate.pdf),
with its transcription beside it, a conversion of the PDF's text layer that
flattens displayed formulas, so the PDF governs wherever the two differ; the
source download is not held. File
pages 1–100 carry printed pages 1–100; every page number on this card and its
result pages is both.

The earlier edition is the Zenodo record 22871622
(https://zenodo.org/records/22871622, read 2026-11-02): version 1.0.0,
published September 21, 2026, doi:10.5281/zenodo.22871622, under CC BY 4.0,
holding a PDF and a source archive. It was not read, and its numbering was not
compared with the held draft.
[[lau_2026_explicit_positive_lower_density/_index|Lau's paper]] cites that
edition.

The paper states (page 99) that AI-assisted tools were used in manuscript
preparation, Lean proof development, code preparation and editorial revision.
A companion Lean 4 development proves eighteen selected statements (page 98):
existence forms of the main convergence theorem and of the fixed-target
theorem, with depth-eleven moment bounds, the vanishing-clock corollaries,
concentration-profile and reference-entropy statements, and the primitive
Fourier decay of Appendix E with its order-6409 specialization. The
coefficient-size comparison, the optimized density formulas and the
refinements of Section 12 remain paper proofs. The draft links the
development and a Palomar registry record without printing their addresses;
the corpus has not built or replayed it.

## Digest and reading status

**Read status: claims checked.** Read clause by clause against the PDF's page
images: Theorems I.1 and I.2, the common-clock bound (I.qualitative), the
vanishing-clock consequence and the constants (I.constants)–(I.rootdensity)
(pages 2–3); the coefficient comparison and Proposition 11.4 (page 61) with
the factors stated after it (page 62); the endpoint remark (page 63); and the
scope of the Lean formalization (page 98). The relation to previous work and
the proof architecture (pages 3–4) were read for orientation. For the
explicit-constant ledger, the definitions and sizes in the constant recipes
were also read against the page images. These are (M.envelope) (page 29),
(R.pool) and (R.score) (pages 40–41), (F.ceilings) (page 47), (D.capacity)
(pages 49–50), (D.densityrecipe) (page 53), Theorem E.1 with (E.recipe)
(page 93), and (E.budget) (page 98). The proofs, the Fourier bound of
Appendix E, the moment certificates and the refinements of Section 12 were not
checked or replayed here.

**Results.**

- [[shaik_2026_positive_density_every_rate/theorem_i_1|Theorem I.1]]
  (page 2): for every real c > 3/log(4/3), the starts reaching 1 within
  c log x ordinary steps have lower natural density at least one computable
  c_* > 0 independent of c.
- [[shaik_2026_positive_density_every_rate/theorem_i_2|Theorem I.2]]
  (page 2): for every positive y with 3 ∤ y, the same range of clocks with an
  effectively defined constant d_y, whatever the orbit does after y.
- [[shaik_2026_positive_density_every_rate/proposition_11_4|Proposition 11.4]]
  (page 61): the baseline density formula exceeds Mazur's printed constant by
  the factor 44416/825, with the mixing coefficient's triple logarithm below
  176 against Mazur's above 2^172.

**Maps and the threshold.** Col is the corpus's ordinary map C, τ_y(x) counts
every application of Col until y is reached, and log is natural. The
threshold c_0 = 3/log(4/3) ≈ 10.428 is the typical ordinary stopping time per
log x: with geometric valuations of mean 2, one Syracuse step costs 3 ordinary
steps on average and shrinks log x by log(4/3) on average (page 2). Mazur's
clock 523/50 sits just above it, and the paper reaches every clock strictly
above it, with the explicit specialization 10431/1000. The endpoint c = c_0
is not proved, and the paper notes that the heuristic mean does not show that
smaller clocks fail (page 63).

**Architecture.** The paper builds on Mazur's weighted inverse trajectories
and terminal counting, but derives its analytic estimates itself (pages 3–4).
It starts from a finite family of odd roots with specified paths to the
target and a root score W > 0, a guaranteed sum of persistent marked weights
divided by their roots. The primitive Fourier decay of the reference law
(Appendix E) is proved from the exact pair process and its binomial
first-passage law with separated phase triangles, after Tao's method;
Section 6 turns it into mixing at every level with exponent 2314/25 and
coefficient C_6 = 2 C_primitive 20^6409 + 2. Moment certificates (second
moments and a direct 3/2-moment), Jensen's and Hölder's inequalities and
residue capacity convert marked mass into distinct sources, and harmonic and
dyadic counting gives the density. The root pool and the coarse residue level
are fixed before the clock, which is why one constant serves every c > c_0.

**Limits.** The density constants are lower bounds; they assert neither density
one nor the existence of a natural density. Proposition 11.4 compares the
paper's formula with Mazur's printed constant only through a conservative
factor, and the paper evaluates neither c_* nor its cutoff in closed form; it
gives effective eventual thresholds for every smaller constant without
assembling a final cutoff formula (page 62). By its own remarks, a
substantially larger absolute bound needs a better root score or further
constraints on the actual sources, besides better concentration estimates
(page 63).

**Bearing on the corpus.** The
[[../wiki/research/g2_divergence/positive_density_constant/loss_ledger|loss
ledger of the explicit-constant attack]] sizes c_* from the paper's recipes and
places it near a tower of six 2s, a derivation of the ledger's, not a statement
of the paper. The other hooks are prospective.
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715,
the corpus's adaptation of Mazur's Theorem 1.1]], has the clock 523/50;
Theorem I.1 states every clock above c_0, with a constant independent of the
clock. Theorem I.2 is a second effective form of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]], beside
[[lau_2026_explicit_positive_lower_density/theorem_1_3|Lau's Theorem 1.3]].
The author's polylogarithmic-descent paper, which this paper cites as its
reference 7 and as a comparison only (page 4), has its own card,
[[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
polylogarithmic descent in natural density]].
