---
name: openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions
title: "OpenAI (2026): Arithmetic classification and non-Pisot singularity for Bernoulli convolutions"
desc: |
  Claims that the unbiased Bernoulli convolution ν_λ is singular for every
  λ < 1/2 and, for λ in (1/2, 1), exactly when λ is approximated from above
  (by targets r with λ < r ≤ λ + 4^(-n)) by retained real algebraic units of
  height one (Theorem 2.1); singularity at the reciprocal of every quartic
  Salem number in (1, 2) (Theorem 5.1) and at the reciprocal of the non-Pisot
  real root of an explicit degree-31 polynomial (Theorem 6.1). Unrefereed
  release preprint; claims checked, proofs unverified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:36:59Z
---

# OpenAI (2026): Arithmetic classification and non-Pisot singularity for Bernoulli convolutions

[[_index|..]]

[[openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions.pdf|openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions.pdf]]: ...

***

OpenAI, *Arithmetic classification and non-Pisot singularity for Bernoulli
convolutions*, OpenAI Math Release preprint, October 3, 2026. Released under the
Apache License 2.0 at <https://github.com/openai/math> (revision adc7f1241),
folder
`preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions.pdf](openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/`
sidecar. The term was read in the release's root LICENSE file (Apache License
2.0) on 2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle
were copied on 2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026,
  author = {{OpenAI}},
  title = {{Arithmetic classification and non-Pisot singularity for Bernoulli convolutions}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/paper.pdf}{OAI:Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 2.1 with the definitions of
Section 2 (displays (2.1)–(2.3)), Lemma 2.2, Propositions 4.1 and 4.2,
Theorem 5.1, Corollary 5.4, Theorem 6.1 and Proposition 6.2, read clause by
clause in the converter's reading copy and confirmed on the page images of
the held PDF for Section 2 through Theorem 2.1 and Lemma 2.2 (pages 3–4),
Propositions 4.1 and 4.2 (pages 10–11), Theorem 5.1 (page 12),
Corollary 5.4 (page 17) and Theorem 6.1 with Proposition 6.2 (page 18); the
abstract and introduction (pages 1–3) were read in the reading copy, and
the statements of Propositions 3.2 and 3.5 and the quantifier matching that
closes Section 3 were read there as architecture.
Correction of 2026-10-07: the description of Theorem 6.1's parameter as a
degree-31 non-Pisot unit was replaced by the print's wording, the non-Pisot
real root of an explicit degree-31 polynomial, since the paper states the
polynomial's degree and not the root's. Correction of 2026-10-07: the
description's statement of Theorem 2.1 was restricted to λ in (1/2, 1), with
every λ < 1/2 singular outright, since the criterion's set contains (0, 1/2)
as a whole and applies the approximation condition only on (1/2, 1).
The proofs of Sections 2–6 and the appendix certificate are not verified,
and the accompanying script was not run. The reading copy numbers results
consecutively (Theorem 1, Theorem 11, Corollary 14, Theorem 15) where the
PDF numbers them by section (Theorem 2.1, Theorem 5.1, Corollary 5.4,
Theorem 6.1); this card and its hooks follow the PDF.

## Contents

Objects (Section 1, page 1; Section 2, pages 3–4). For 0 < λ < 1 the
unbiased Bernoulli convolution ν_λ is the law of Σ_{n≥0} ε_n λ^n with
independent fair signs ε_n ∈ {−1, 1}; its bit form μ_λ, the law of
Σ u_n λ^n with independent fair bits u_n ∈ {0, 1}, is carried to ν_λ by
the affine map Y = 2X − (1 − λ)^{−1} and has the same measure type.
Bernoulli convolutions are of pure type, singular or absolutely
continuous, singular for λ < 1/2 and uniform at λ = 1/2 (Lemma 2.2,
page 4). For integers n ≥ 1 and d ≥ 2,
R(n, d) is the finite set of real algebraic units r ∈ (1/2, 1) of degree dn
whose minimal polynomial has all coefficients in {−1, 0, 1} and is
irreducible modulo 2; π_n(p_r) is the vector of the first n coefficients of
that polynomial, signed so that the constant coefficient is −1;
W_n(r; d) is the set of projections π_n(p_q) over q ∈ R(n, d) with
|q − r| ≤ 4^{−n} (display (2.1)); and R_*(n, d, j) retains those r for which
at least 2^n/d of the 2^n closed coordinate orthants O_u, u ∈ {0, 1}^n,
each contain at least j(2r)^n vectors of W_n(r; d) (display (2.2)). All of
these are finite objects defined by polynomial arithmetic and exact
algebraic comparison alone. Logarithms are natural unless a base is named,
and every decimal constant in the paper's estimates denotes an exact
rational (pages 2–3).

Results. Theorem 2.1 (Arithmetic criterion, page 3): with
C = (0, 1/2) ∪ [(1/2, 1) ∩ ⋃_{d≥2} ⋂_{j≥1} limsup_{n→∞}
⋃_{r∈R_*(n,d,j)} [r − 4^{−n}, r)] (display (2.3)), ν_λ is singular if and
only if λ ∈ C and absolutely continuous if and only if λ ∉ C, for every
λ ∈ (0, 1), and liminf in place of limsup defines the same set. The paper
stresses (pages 1 and 3) that this is an infinite one-sided approximation
condition, not a membership algorithm, and that the theorem "does not
supply a finite decision procedure for arbitrary real inputs". Section 4
(pages 10–11) recovers the classical classes through the criterion:
Garsia's absolutely continuous parameters, 1/β ∉ C when β ∈ (1, 2) is an
algebraic integer of absolute norm 2 all of whose conjugates have modulus
greater than 1 (Proposition 4.1, page 10), and Erdős's singular reciprocal
Pisot parameters, 1/β ∈ C for every Pisot β ∈ (1, 2) (Proposition 4.2,
page 11). Theorem 5.1 (page 12): for every Salem number β ∈ (1, 2)
of degree four, ν_{1/β} is singular with respect to Lebesgue measure,
although by Salem's theorem its Fourier transform tends to zero;
Corollary 5.4 (page 17) names two such parameters, the real roots
β_1, β_2 > 1 of x^4 − x^3 − x^2 − x + 1 and x^4 − 2x^3 + x^2 − 2x + 1.
Theorem 6.1 (page 18): the polynomial
p(t) = t^31 − 2t^30 + Σ_{j=0}^{9} (t^{3j+1} − t^{3j}) (display (6.1),
page 17) has a unique real root β ∈ (1.8392, 1.8393), β is not a Pisot
number, and ν_{1/β} is singular; the paper states the polynomial's degree,
not the root's, and makes no irreducibility claim;
Proposition 6.2 (page 18) locates the other roots outside the unit circle
as one conjugate pair α, ᾱ with 1.0002089 < |α|^2 < 1.0002094, all
fourteen remaining pairs having modulus below 0.994.

Proof architecture and non-claims (pages 1–2, 5–11, 12–25). The criterion's
forward direction (Section 2.2) shows that a large cluster of coefficient
vectors forces the measure onto a set of small Lebesgue measure; the
converse (Section 3) turns concentration into many close prefix sums with
opposite first bits (Proposition 3.2, page 6), completes each difference
vector to a height-one polynomial with a root just above the parameter
through a uniform finite-order nonvanishing estimate and irreducible
completions modulo 2 (Proposition 3.5, page 9), and matches the quantifiers
so that one degree multiplier d serves every crowding level j. Theorem 5.1
localizes Fourier phases by trace identities of algebraic multipliers whose
unit-circle conjugates shrink faster than the cosine losses accumulate, and
separates the phases into disjoint blocks of signs whose averages
concentrate under ν_{1/β} while tending to zero in Lebesgue mean square.
Theorem 6.1 counts word vectors in a lattice whose expanding volume grows
slightly faster than β^N and beats that excess with a positive
trigonometric product that has bounded integral but grows exponentially on
typical words; a finite-state description of nearly cancelling frequencies
controls the integral, and Appendix A (pages 25–35) gives a rational
certificate for the root enclosures and the moment inequalities, stated so
that it does not depend on the accompanying script.
What the paper does not claim: any dimension statement, any Fourier-decay
rate, any statement outside the unbiased two-map real family, or the
measure type of a general non-Pisot algebraic parameter; the criterion is
not a membership algorithm. The release's Lean catalog
(`lean/formalization.yaml`) lists no formalization for this manuscript.

## Bears on

**Bears on.** Background only, and every hook is prospective: no corpus
claim or research page consumes the measure type of a real Bernoulli
convolution. [[dynamics_rigidity|The rigidity shelf]] holds the card beside
[[varju_2016_bernoulli_convolutions/_index|Varjú's 2016 survey]] as the
current state of the Bernoulli-convolution toolkit that the shelf keeps
for
[[../wiki/research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|L440's middle-range-decay door]]
and
[[../wiki/research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay/_index|L435's inhomogeneous character-decay door]].
The transfer gap is the shelf's and is sharper here: both doors need decay
of the Fourier coefficients of a 3-adic (L435) or 2-adic (L440) residue law
at complex frequencies with power savings, while this paper's objects are
real measures and its two singularity theorems are concentration
statements with no rate, stated at parameters where the Fourier transform
does tend to zero. The Pisot numbers on the g1 tower's
`pisot_collar_skeleton` route are roots of recurrences for ray skeletons,
not Bernoulli-convolution parameters, and no hook is placed there.
