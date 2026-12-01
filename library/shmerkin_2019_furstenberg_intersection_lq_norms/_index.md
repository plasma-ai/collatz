---
name: shmerkin_2019_furstenberg_intersection_lq_norms
title: "Shmerkin (2019): On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions"
desc: |
  Pablo Shmerkin, Ann. of Math. 189 (2019), 319–391 (arXiv:1609.07802v3
  read): an inverse theorem for the decay of L^q norms under convolution
  (Theorem 2.1), the L^q dimensions of dynamically driven self-similar
  measures (Theorem 1.11), and as a corollary Furstenberg's intersection
  conjecture for every affine copy (Theorem 1.2). The engine of L526's
  shmerkin_flattening_ceiling lead and one leg of L528's
  ladder_slicing_two_base_repulsion. PDF read in part; claims checked,
  proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:22Z
updated: 2026-12-01T19:18:10Z
---

# Shmerkin (2019): On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions

[[_index|..]]

***

## Source and access

Pablo Shmerkin, *On Furstenberg's intersection conjecture, self-similar
measures, and the L^q norms of convolutions*, Annals of Mathematics (2)
**189** (2019), no. 2, 319–391, DOI
[10.4007/annals.2019.189.2.1](https://doi.org/10.4007/annals.2019.189.2.1);
[arXiv:1609.07802](https://arxiv.org/abs/1609.07802). The arXiv listing
(<https://arxiv.org/abs/1609.07802v3>, read 2026-10-18) gives that
journal reference, three versions (v1 25 September 2016, v2 18 October
2017, v3 21 November 2018), and the comment that v3 incorporates the
referees' suggestions.

The first page's arXiv stamp reads `arXiv:1609.07802v3 [math.DS] 21 Nov
2018`, so the file is arXiv's PDF of v3, fetched from
`https://arxiv.org/pdf/1609.07802v3`; it has 68 pages, typeset, and its
page numbers are the PDF page numbers. Page numbers below are those of
v3, not of the Annals print, which was not inspected. The arXiv record
names arXiv's non-exclusive distribution license
(`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`, in the arXiv
record and on the listing read 2026-10-18), every other right
reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Pages 1–21, 38–45 and 54–60 were read on the page images; the rest was
read only through its section titles (pages 1–2) and a search of the text
layer.

**Main results (pages 2–12).** Theorem 1.2 (page 5): for multiplicatively
independent p, q ∈ N_{≥2}, closed sets A, B of the circle invariant under
T_p, T_q respectively (T_p(x) = px mod 1), and every invertible affine map
g : R → R, the upper box dimension of A ∩ g(B) is at most
max(dim_H A + dim_H B − 1, 0) — Furstenberg's Conjecture 1.1 (page 3) in
a strong form. Page 15 notes that Meng Wu proved Theorem 1.2
simultaneously and independently by purely ergodic-theoretic methods.
Theorem 1.3 (page 6): outside a set of λ ∈ (1/2, 1) of zero Hausdorff
dimension the Bernoulli convolution ν_λ has a density in L^q for every
finite q > 1, and a continuous density for λ ∈ (1/√2, 1) outside a
second such set; Theorem 1.5 (page 6) gives the Frostman bound
ν_λ(B(x, r)) ≤ C r^{1−ε} off Hochman's exceptional set (Definition 1.4).
Definition 1.6 (page 8) sets the L^q spectrum τ_μ(q) and L^q dimension
D_μ(q) = τ_μ(q)/(q − 1) through dyadic sums Σ μ(I)^q, logarithms to base
2. A model (X, T, Δ, λ) generates the dynamically driven self-similar
measures μ_x = ∗_{i≥0} S_{λ^i} Δ(T^i x) (1.3) (page 11); it is pleasant
(Definition 1.9, page 11) when X is compact metric, T uniquely ergodic,
the μ_x non-atomic on a fixed bounded interval and x ↦ μ_x continuous off
a null set, and has exponential separation (Definition 1.10, page 12)
when for almost every x the atoms of μ_{x,n} are distinct and
λ^{Rn}-separated for infinitely many n. Theorem 1.11 (page 12), the main
theorem: for a pleasant model with exponential separation, x ↦ Δ(x)
continuous almost everywhere and the number of atoms of Δ(x) uniformly
bounded, for every q ∈ (1, ∞) the L^q dimension of μ_x exists and equals
min(∫ log ‖Δ(x)‖_q^q dℙ/((q − 1) log λ), 1), uniformly and for all x.

**The inverse theorem (pages 17–21).** For 2^{−m}-measures (probability
measures on 2^{−m}Z ∩ [0, 1)), Young's inequality gives
‖μ ∗ ν‖_q ≤ ‖μ‖_q. Theorem 2.1 (page 20): given q ∈ (1, ∞), δ > 0 and
D_0 ∈ N, there are ε > 0 and D ≥ D_0 such that for all large ℓ, with
m = ℓD, if ‖μ ∗ ν‖_q ≥ 2^{−εm}‖μ‖_q then, after translating μ and ν by
multiples of 2^{−m}, there are A ⊂ supp μ and B ⊂ supp ν with
‖μ|_A‖_q ≥ 2^{−δm}‖μ‖_q and ν(B) ≥ 2^{−δm}, μ and ν constant on A and B
up to a factor 2, regular branching numbers R′_s and R″_s across the
scales 2^{−sD}, s ∈ {0, …, ℓ − 1} (A-i to A-iv, B-i to B-iv), (v) for
each s either R″_s = 1 or R′_s ≥ 2^{(1−δ)D}, and (vi) the set S of
scales with R′_s ≥ 2^{(1−δ)D} satisfies
log ‖ν‖_q^{−q′} − δm ≤ D|S| ≤ log ‖μ‖_q^{−q′} + δm, q′ = q/(q − 1). The
remarks on page 21 say the theorem fails for q = 1 and q = ∞, that its
proof is elementary (asymmetric Balog–Szemerédi–Gowers after Tao–Vu, and
Bourgain's structure for sets with small doubling), and, quoted, "The
value of ε is effective in principle, although it is certainly very poor;
the worst loss occurs in the application of the asymmetric
Balog-Szemerédi-Gowers Theorem".

**Flattening (pages 38–45).** Theorem 5.1 (pages 38–39): for a pleasant
model, the function T(q) of Proposition 4.6, and q > 1 with T
differentiable at q and T(q) < q − 1, given σ > 0 there is
ε = ε(σ, q) > 0 such that for m large in terms of all previous
parameters, every 2^{−m}-measure ν with ‖ν‖_q^{q′} ≤ 2^{−σm} and every
x ∈ X satisfy ‖ν ∗ μ_x^{(m)}‖_q^q ≤ 2^{−(T(q)+ε)m}. Its proof (pages
39–42) applies Theorem 2.1 once and plays the branching it forces against
the multifractal regularity of Section 4. Proposition 5.2 and the proof of
Theorem 1.11 follow (pages 42–45); the latter uses unique ergodicity
(5.13) and the exponential separation of almost every x.

**Theorem 1.2's proof (pages 54–57).** Theorem 7.2 (pages 54–55): for
homogeneous self-similar measures η_1, η_2 with contractions λ_2 < λ_1,
log λ_2/log λ_1 ∉ Q, and polynomial-value lower bounds
|P_j(λ_j)| ≥ λ_1^{Rn} for infinitely many n,
D(η_1 ∗ η_2, q) = min(D(η_1, q) + D(η_2, q), 1) for every q > 1; the
model is an irrational rotation, and exponential separation for almost
every x is proved by a measure count over x (page 55). Corollary 7.3
(page 56) is the intersection bound for self-similar sets under the open
set condition, and Theorem 1.2 follows (pages 56–57) by enclosing A and B
in p^N- and q^N-Cantor sets of nearly the same dimension. Corollary 7.4
(page 57) and Theorem 7.5 (page 58) extend the convolution formula;
Section 8 (from page 60) treats projections and sections of planar
self-similar sets. Sections 3, 4, 6 and 9 were not read.

**How the consumers use it.** The slicing and flattening leads are listed on the
[[../wiki/research/leads|research leads index]]. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/shmerkin_flattening_ceiling/_index|shmerkin_flattening_ceiling
lead]] seeks an explicit coarse-scale L^q window-multiplicity bound,
every constant named, for the balanced conditional convolutions of a
shortcut word's carry law, with Theorem 2.1 (page 20) as the finite
dyadic inverse theorem whose structured alternative a bespoke decay
argument must exclude. Its earlier operation, the inverse theorem
applied once per peel step to an explicit two-point convolution, is
refuted: top peeling mixes two different child laws, and the carry law
of the cell (A,K) = (3,1), with support {1,2,4}, is no positive
convolution of two nonsingleton factors; the lead now runs through the
exact conditional convolution at a balanced cut. The print supplies the
inverse theorem (Theorem 2.1) and one application of it per flattening
step (Theorem 5.1), but no explicit constant: ε exists, depends on q and
δ (on σ and q in Theorem 5.1), and is "effective in principle" and "very
poor" by page 21's own account, so the lead's accumulated-loss test,
whether the loss at every merge stays below the cycle consumer's entropy
margin once made explicit, is not settled by the print. If Theorem 5.1
is used, the lead keeps its pleasant-model setting (Definition 1.9) and
its hypotheses that T is differentiable at q with T(q) < q − 1 as
separate hypotheses, which matches the theorem as read.
The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|ladder_slicing_two_base_repulsion
lead]] cites the intersection theorem as proved independently by
Shmerkin, through an inverse theorem for L^q norms of convolutions, and
by Wu, and as bounding what a ×2-invariant set shares with every affine
copy of a ×3-invariant set: Theorem 1.2 states exactly that, for every
invertible affine g. Its remark that no linear forms in logarithms enter
holds for this paper as read: the exponential separation in Theorem 7.2
is a measure count, and the text layer names neither Baker nor linear
forms anywhere. [[yu_han_2021_tams_arxiv/_index|Han Yu (2021)]] restates
the theorem as its Theorem 1.3; the max in Theorem 1.2 here confirms the
standard form against that print's "min". Prospective: no page consumes
a statement of this paper at a claim row; the
shmerkin_flattening_ceiling lead has been probed, as above, and the
ladder_slicing_two_base_repulsion lead has not.

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/_index|full P5 affine translation-energy test]]
compares the conclusion currencies of Theorems 1.2 and 2.1 with an
absolute count across dyadic scales. Its finite convolutions already
attain the minimum energy allowed by their exact diagonals. Subtracting
those diagonals after summing the translation counts yields a sufficient
collision criterion, but neither source theorem supplies its all-scale
arithmetic bound. This use imports no exclusion theorem or asymptotic
estimate from the paper.

[[../wiki/research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass past the bit length]]
records a reading of Theorems 1.2, 1.11 and 2.1 against an estimate for
the weighted law of the parities of a shortcut word over an interval of
starts. The model (1.3) of Theorem 1.11 (pages 10 and 11) is not met:
the independent pieces of a word are dilates by 2-adic units, with no
small size on the circle, and the digits whose sizes are in geometric
progression are not independent. Theorem 2.1 applies to the pieces and
gives no bound for an interval. The slicing statement of Theorem 1.2
needs a real ratio, and the law is self-similar in the 2-adic metric
only. This use imports nothing from the paper.

**Read status: claims checked** — Theorem 1.2 (page 5), Theorems 1.3 and
1.5 (page 6), Definitions 1.6, 1.9 and 1.10 and Theorem 1.11 (pages 8–12),
Theorem 2.1 and the remarks after it (pages 20–21), Theorem 5.1 (pages
38–39), Theorem 7.2 and Corollary 7.3 (pages 54–56), read clause by
clause on the page images. No proof is verified: the proofs of Theorem
5.1, Proposition 5.2, Theorem 1.11, Theorem 7.2 and Theorem 1.2 were read
as exposition, and the proof of Theorem 2.1 (Section 3) and Sections 4,
6 and 9 were not read. This card extracts no result page.
