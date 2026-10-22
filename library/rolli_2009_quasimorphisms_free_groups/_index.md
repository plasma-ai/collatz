---
name: rolli_2009_quasimorphisms_free_groups
title: "Rolli (2009): Quasi-morphisms on free groups"
desc: |
  On a free group of rank at least 2, a bounded odd weight σ on the exponents
  of the syllables s^k gives a quasimorphism g_σ of defect at most 3‖σ‖_∞
  (Proposition 2.1), exactly def σ (Proposition 2.4), with σ ↦ [∂g_σ]
  injective into H^2_b (Proposition 2.2) and Gromov norm def σ (Proposition
  3.8); also free products and groups without small subgroups. L337's
  rolli_syllable_weights lead takes the construction and its seam bound as
  a template. arXiv v2 read; claims checked, proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:04:53Z
updated: 2026-10-19T07:38:05Z
---

# Rolli (2009): Quasi-morphisms on free groups

[[_index|..]]

***

## Source and access

Pascal Rolli, *Quasi-morphisms on Free Groups*, arXiv:0911.4234 [math.GR]
(2009), 13 pages; the abstract calls it an extract from the author's Master
thesis at ETH Zürich. The arXiv abstract page lists v1 (23 November 2009) and
v2 (24 November 2009, "minor corrections") and no journal reference
(https://arxiv.org/abs/0911.4234v2, read 2026-10-19). The first page's arXiv
stamp reads `arXiv:0911.4234v2 [math.GR] 24 Nov 2009`, so the file read is
arXiv's PDF of v2 (`https://arxiv.org/pdf/0911.4234v2`), the version the arXiv
record names. The arXiv record names arXiv's non-exclusive
distribution license (`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`),
every other right reserved, and the PDF prints no other notice; the term is
`reserved`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The file's pages are the printed pages 1–13. The paper gives a simpler proof
that the second bounded cohomology of a non-abelian free group is infinite
dimensional, using quasimorphisms built from weights on syllable exponents
instead of Brooks's counting quasimorphisms, computes the Gromov norm of their
classes, and carries the construction to free products and to targets
without small subgroups.

**Section 1 (pages 2–3).** A quasimorphism f: Γ → R has finite defect
def f = sup |f(x) + f(y) − f(xy)|, and is trivial when it is a homomorphism
plus a bounded map; with ∂f(x, y) = f(y) − f(xy) + f(x), Proposition 1.1
(page 3) identifies the quasimorphisms modulo the trivial ones with
EH^2_b(Γ, R), the kernel of the comparison map from bounded to ordinary
cohomology in degree two, and Corollary 1.2 (page 3) with H^2_b(Γ, R) when
H^2(Γ, R) = 0.

**Section 2 (pages 3–6).** Let F = F(S) be free on a set S with |S| ≥ 2. A
power is an element s^k with s ∈ S and k ∈ Z, and every nontrivial element has
a unique shortest factorization x = x_0 ⋯ x_n into powers (its syllables).
For a bounded real sequence σ, extended to an odd function on Z, g_σ(s^k) =
σ(k) and g_σ(x) = g_σ(x_0) + ⋯ + g_σ(x_n) (page 4). Proposition 2.1
(page 4): g_σ is a quasimorphism; the proof writes the factorization of xy,
in which the syllable pairs that cancel completely contribute
σ(k) + σ(−k) = 0 by oddness, so only a merged syllable z and its two parents
remain, and |g_σ(x) + g_σ(y) − g_σ(xy)| ≤ 3‖σ‖_∞. Proposition 2.2 (page 4):
the linear map σ ↦ [∂g_σ]_b from the bounded sequences to H^2_b(F, R) is
injective. Corollary 2.3 (page 5): H^2_b(F, R) is infinite dimensional.
Remark (i) (page 5): the argument holds "with slight modification" for a
uniformly bounded family σ = (σ_s)_{s ∈ S}, one weight per generator, with
g_σ(s^k) = σ_s(k). Proposition 2.4 (page 5): ‖∂g_σ‖_∞ = def g_σ = def σ, the
defect of σ as a map Z → R.

**Section 3 (pages 6–9).** Proposition 3.2 (page 7) splits every
quasimorphism as its homogenization f^h(x) = lim f(x^n)/n plus a bounded map,
Corollary 3.3 (page 7) represents each class in EH^2_b by a homogeneous
quasimorphism modulo homomorphisms, and Corollary 3.4 (page 7) makes every
quasimorphism on an abelian group trivial. Lemma 3.5 (pages 7–8) computes
g_σ^h, Proposition 3.6 (page 8) gives ‖∂g_σ^h‖_∞ ≥ 2‖∂g_σ‖_∞, Proposition 3.7
(page 8) is Bavard's bound ‖[∂φ]_b‖ ≥ ‖∂φ‖_∞/2 for homogeneous φ, and
Proposition 3.8 (page 8) concludes that the Gromov norm of [∂g_σ]_b is def σ.

**Sections 4–5 (pages 9–12).** For a free product Γ of a family (Γ_s)_{s ∈ S}
of nontrivial groups, |S| ≥ 2, and a uniformly bounded family of bounded odd
maps σ_s: Γ_s → R (odd meaning σ_s(x^{-1}) = −σ_s(x)), g_σ sums σ_{s_i}(x_i)
over the factorization of x into factor elements. Proposition 4.1 (page 9):
g_σ is a quasimorphism, and its proof gives |∂g_σ| ≤ 3 sup_s ‖σ_s‖_∞.
Proposition 4.2 (page 10): σ ↦ [∂g_σ]_b is a linear injection into
EH^2_b(Γ, R). Remark (i)
(page 10): F(S) is the free product of copies of Z, and σ_s = σ for every s
gives Section 2's maps. Corollary 4.3 (page 10): PSL_2(Z) has a nontrivial
quasimorphism. Section 5 (pages 11–12) replaces R by a group with a
bi-invariant metric and no small subgroups (Propositions 5.1–5.2).

**A slip in Lemma 3.5** (the corpus's own reading, author-recorded). Part (i)
says g_σ^h(x) = 0 when x is a power and g_σ^h(x) = g_σ(x) − ∂g_σ(x, x)
otherwise. For x = s t s^{-1}, which is not a power, g_σ(x^n) = σ(n), so
g_σ^h(x) = 0, while g_σ(x) − ∂g_σ(x, x) = σ(2) − σ(1). The step that fails is
the proof's claim that ∂g_σ(x^k, x) = ∂g_σ(x, x) for every k ≥ 1 when x is
not a power; the formula holds when x is not conjugate to a power, since
g_σ(x^n) is then affine in n. The words that Proposition 3.6 feeds to the
lemma are not conjugate to powers once k + l ≠ 0, which holds when ε is
below def σ, so that use stands; the proof of Proposition 3.6 also cites a
"Proposition 1.4" that is Proposition 2.4.

**Prospective consumers.**
[[../wiki/research/g0_cycles/necklace_gcd_package_l337/leads/rolli_syllable_weights/_index|L337's
rolli_syllable_weights lead]] takes the paper as the template for the
perpetuity lead's attack, a twin-odd function of bounded defect on the word
language with nonzero homogenization. Its statements against the print. The
display φ(a^{n_1} b^{m_1} a^{n_2} b^{m_2} ⋯) = Σ λ_1(n_i) + Σ λ_2(m_j) for
arbitrary bounded odd λ_1, λ_2: Z → R is the case S = {a, b} of Section 4,
with Γ_a = Γ_b = Z, σ_a = λ_1 and σ_b = λ_2 (Proposition 4.1 with Remark (i)
on page 10, or Remark (i) on page 5); Section 2's own construction uses one
weight for every generator. The "explicit defect bound" is 3 sup_s ‖σ_s‖_∞
(in the proof of Proposition 4.1), and the exact value def σ (Proposition
2.4) is proved for one weight only. The "uncountably many linearly independent nonzero classes"
are not a phrase of the print, which states the injectivity (Propositions 2.2
and 4.2) and the infinite dimension (Corollary 2.3); they follow, since the
space of bounded sequences has uncountable dimension. The lead's point (a),
that the defect argument is local at the seam and uses only boundedness and
oddness of the weights, matches the proof of Proposition 2.1. Its transfer to
the corpus's free word monoid is the lead's own: the paper treats groups
only, and in a monoid, where nothing cancels, the only seam term is
λ(n + m) − λ(n) − λ(m) for a merged run, so oddness is not needed there. A
nonzero class in EH^2_b corresponds, by Corollary 3.3, to a homogenization
that is not a homomorphism; a homogenized witness computed through Lemma 3.5
should use it in the corrected form above. The
[[../wiki/research/g0_cycles/necklace_gcd_package_l337/leads/_index|L337
leads index]], the
[[../wiki/research/g0_cycles/necklace_gcd_package_l337/_index|necklace gcd
package collection]], the [[../wiki/research/g0_cycles/_index|g0 cycles
research index]] and the [[../wiki/research/leads|research leads list]] name
the lead and the paper as navigation only. The lead cites this card and
carries the citation as tier-0 context; nothing consumes a statement of it.

**Read status: claims checked.** Proposition 1.1, Corollary 1.2 and the
definitions of Section 1 (pages 2–3), the construction of g_σ, Propositions
2.1, 2.2 and 2.4, Corollary 2.3 and Remark (i) (pages 4–5), Proposition 3.2,
Corollaries 3.3–3.4, Lemma 3.5 and Propositions 3.6–3.8 (pages 7–8), and the
construction, Propositions 4.1–4.2 and Remark (i) of Section 4 (pages 9–10)
were read clause by clause on the page images of all thirteen pages. The
proofs were read as exposition and are not verified; the slip in Lemma 3.5
was found in that reading. Section 5 was read for its statements only. This
card extracts no result page.
