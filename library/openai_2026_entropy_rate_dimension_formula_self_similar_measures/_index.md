---
name: openai_2026_entropy_rate_dimension_formula_self_similar_measures
title: "OpenAI (2026): The entropy-rate dimension formula for self-similar measures on the line"
desc: |
  Claims dim_H mu = min{1, h_RW/chi} for every finite self-similar measure
  on the real line: signed unequal ratios, repeated maps and exact overlaps
  allowed, no separation hypothesis, h_RW the composed random map's entropy
  rate, chi the Lyapunov exponent; without exact overlaps the attractor has
  dimension min{1, s_*}. Unrefereed release preprint; claims checked;
  Theorem 1.1 and Corollaries 6.3 and 6.4 formally verified, the rest not.
  Archimedean, dimension only, no effective scale bound.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-08T13:38:09Z
---

# OpenAI (2026): The entropy-rate dimension formula for self-similar measures on the line

[[_index|..]]

[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/openai_2026_entropy_rate_dimension_formula_self_similar_measures.pdf|openai_2026_entropy_rate_dimension_formula_self_similar_measures.pdf]]: ...

[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/theorem_1_1|theorem_1_1]]: For every finite indexed family of real affine contractions with signed,
possibly unequal ratios and every strictly positive weight vector, the
self-similar measure has Hausdorff dimension min{1, h_RW/chi}; exact
overlaps and repeated generators allowed, no separation hypothesis.
Claims checked; formally verified by a Lean build of the release's proof
with its statement audited; archimedean, no effective scale bound.

***

OpenAI, *The entropy-rate dimension formula for self-similar measures on the
line*, OpenAI Math Release preprint, September 24, 2026. Released under the
Apache License 2.0 at <https://github.com/openai/math> (revision adc7f1241),
folder
`preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026`;
the held PDF, `main.pdf` in the release, is retained as
[openai_2026_entropy_rate_dimension_formula_self_similar_measures.pdf](openai_2026_entropy_rate_dimension_formula_self_similar_measures.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_entropy_rate_dimension_formula_self_similar_measures/`
sidecar. The term was read in the release's root LICENSE file (Apache License
2.0) on 2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle
were copied from the release at that revision.

```bibtex
@misc{OAI:The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026,
  author = {{OpenAI}},
  title = {{The entropy-rate dimension formula for self-similar measures on the line}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/main.pdf}{OAI:The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1, the conventions of
Section 1 (displays (1.1)–(1.4)), Lemma 2.3, Lemma 2.4, Definition 3.1,
Lemma 3.2, Proposition 4.2, Lemma 6.1 and Corollaries 6.2–6.5, read clause
by clause on the page images of the held PDF (no converter reading copy was
available at the time of reading; the copy beside the PDF is a later seed
from the TeX source, not checked against the statements); the abstract, the
introduction's background and strategy (pages 1–4), the closing non-claims
paragraph (page 20) and the references (pages 21–22) were read. The proofs of
Sections 2–5 were followed for architecture only and are not checked here;
the admissible constant C_k = 60000 k^4 is the paper's statement, not
recomputed here. Theorem 1.1 and Corollaries 6.3 and 6.4 are formally
verified instead, as recorded below.

## Contents

Objects (Section 1, pages 1–2). Φ = (φ_i)_{i∈Λ} is a finite nonempty indexed
family of real affine contractions φ_i(x) = r_i x + t_i with 0 < |r_i| < 1,
signed and possibly unequal ratios, and distinct symbols may name the same
map; p = (p_i) is a strictly positive probability vector, and μ = μ_{Φ,p} is
the unique Borel probability measure with μ = Σ_i p_i (φ_i)_* μ. An exact
overlap is an equality φ_u = φ_v of composed maps for distinct words of the
same length, slope and translation both equal; every overlap is allowed.
G_n = φ_{I_1} ∘ ⋯ ∘ φ_{I_n} is the composed map of n independent symbols with
law p, and its entropy counts maps, not words. Logarithms are to base two;
the random-walk entropy rate is h_RW(Φ, p) = lim_n H(G_n)/n = inf_n H(G_n)/n
(display (1.1)), the Lyapunov exponent is χ(Φ, p) = −Σ_i p_i log|r_i| > 0,
and dim_H ν = inf{dim_H E : ν(E) > 0}, which for an exact-dimensional
measure agrees with the other Hausdorff conventions; the paper takes exact
dimensionality from Feng–Hu, the only outside dimension theorem its proof
uses (page 3).

Results.
[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/theorem_1_1|Theorem 1.1]]
(page 2): for every such Φ and p,
dim_H μ_{Φ,p} = min{1, h_RW(Φ, p)/χ(Φ, p)}, with no separation hypothesis;
exact overlaps and repeated generators are allowed, and the cases h = χ and
h > χ are included. The paper says this proves the entropy-rate dimension
conjecture, which it attributes to Conjecture 3 of Varjú's 2026 arXiv survey
*Entropy rates in the dimension theory of self-similar measures*
(arXiv:2509.22042v2, its reference [22]); the corpus does not hold that
survey, and the 2016 Varjú survey it does hold is not cited by the paper.
Section 6 (pages 19–20) derives the no-overlap specializations: without
exact overlaps H(G_n) = nH(p), so dim_H μ = min{1, H(p)/χ} (Corollary 6.2);
the attractor K_Φ has dim_H K_Φ = min{1, s_*} with Σ_i |r_i|^{s_*} = 1
(Corollary 6.3); for m ≥ 2 maps with a common ratio 0 < λ < 1,
dim_H μ = min{1, H(p)/log(1/λ)} (Corollary 6.4), in particular for the
three maps λx, λx + 1, λx + t (Corollary 6.5). Lemma 6.1 (page 19) reduces
an exact overlap between words of different lengths to one between words of
equal length.

Proof architecture and non-claims (pages 3–4, Sections 2–5, page 20). The
upper bound d ≤ min{1, h/χ} is a covering argument (display (1.3), page 4).
The lower bound assumes d < 1 and dχ < h and derives a contradiction from
three estimates. Uniform nonsaturation (Lemma 2.3, page 6): an
exact-dimensional self-similar μ of dimension d < 1 has
δ := inf_{v>0} Δ_v(μ) > 0, where Δ_v = 1 − G_{v,2v} is the one-bit entropy
deficit between scales v and 2v; the paper argues δ > 0 by contradiction, and
δ has no explicit value. The finite-law pair bound (Lemma 3.2, page 9): for
every integer k ≥ 1 there is a finite C_k such that every finitely supported
probability law ν on R and every ρ > 0 satisfy
k(H(ν) − H^0_ρ(ν)) ≤ log|kF| + C_k Σ_{ℓ : 2^{−ℓ} ≤ 2ρ} c_ℓ(ν), with
F = supp ν, kF the k-fold sumset, H^0_ρ the fixed-grid entropy at scale ρ,
and c_ℓ(ν) the pair capacity of Definition 3.1 (page 9), the largest total
weight of fair two-point laws at distances in [2^{−ℓ}, 2^{1−ℓ}) whose
weighted sum is a submeasure of ν; the constant is independent of the
smallest positive distance in F, and the proof says one may take
C_k = 60000 k^4 (page 11). The two-point gain (Lemma 2.4, page 8), for a
bounded X, an independent fair bit J and 0 < s < v < t,
G_{s,t}(X + vJ) − G_{s,t}(X) ≥ Δ_v(X) − s/v − v/t, converts each fair pair
into entropy gain. Section 4 conditions the coding on block types so that
the pair mass sits in finite bands of scales (Proposition 4.2, page 14,
where for the band endpoints "no growth bound on B_n is asserted"), and
Section 5 sums disjoint windows of gain. What the paper does not claim:
absolute continuity (page 2), any effective separation or quantitative
rate, and in particular the finite upper endpoints of the scale ranges used
in the proof "have no asserted effective bound" (page 20); no quantitative
separation of distinct cylinder translations is used (page 15). The
release's Lean catalog (`lean/formalization.yaml`) lists this manuscript
with the declaration `OAI.EntropyRateDimension.entropy_rate_dimension` in
`OAI/MeasureTheory/SelfSimilar/Main.lean`; the build recorded below covers
that declaration and two corollaries, and no further credit follows from the
listing.

**Formal verification.** Theorem 1.1 and Corollaries 6.3 and 6.4 are formally
verified. This corpus's verification built
`OAI.EntropyRateDimension.entropy_rate_dimension`,
`OAI.EntropyRateDimension.Extensions.homogeneous_dimension_direct` and
`OAI.CorSetReference.cor_set` from the release's Lean development at revision
adc7f1241 with toolchain `leanprover/lean4:v4.34.1` on 2026-10-08 and checked
their axioms, which are exactly `propext`, `Classical.choice` and
`Quot.sound`; the release's comparator challenges
`lean/ComparatorChallenges/SelfSimilar.lean` and
`lean/ComparatorChallenges/SelfSimilarCorollaries.lean` pin the declarations,
and their fingerprints were found identical to the challenges. An audit of
each Lean statement clause by clause against the theorem page found that the
first states Theorem 1.1 in full: every finite nonempty family of signed
contractions, every strictly positive weight vector and every self-similar
probability measure, with exact overlaps counted as the paper counts them and
no separation hypothesis. The second states Corollary 6.4, adding the
trivially true case of a single map, and the third states Corollary 6.3 with
the attractor's compactness and the existence and uniqueness of the similarity
dimension. Not certified: Corollaries 6.2 and 6.5, which the Lean development
does not state.

## Bears on

**Bears on.** Every hook is prospective: no corpus claim or research page
consumes a statement of this paper, and each hook carries the same transfer
gap, which is that the theorem is archimedean (real self-similar measures,
Hausdorff dimension on the line) and gives no effective scale bound, while
the corpus's objects live in Z_2 and Z_3 and its kills need explicit
per-step constants. [[dynamics_rigidity|The rigidity shelf]] holds the card
beside the ×2×3 rigidity sources, and
[[varju_2016_bernoulli_convolutions/_index|Varjú's 2016 survey card]]
records how the paper's claim relates to the conjecture it names.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/shmerkin_flattening_ceiling/_index|The L526 cycle front's flattening-ceiling lead]]
borrows single-scale flattening with explicit constants and pre-registers a
constant per-step loss as a kill: Lemma 3.2 is a candidate ingredient there
because its constant is explicit and separation-free, but the deficit δ it
is paired with has no explicit value, so the kill is not answered.
[[../wiki/research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|L440's middle-range-decay door]]
and
[[../wiki/research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay/_index|L435's inhomogeneous character-decay door]]
need 2-adic or 3-adic Fourier decay with power savings, which a real-line
dimension identity does not supply. The three dimension-argument leads
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|L9's Furstenberg-slicing import]],
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|L528's ladder-slicing lead]]
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|L527's family-seed Cantor-avoidance lead]]
each name a self-similar or self-affine set whose dimension they would need;
a formula that tolerates exact overlaps and needs no separation hypothesis
is a candidate tool there once an archimedean model of the 2-adic object is
built, and nothing more.
