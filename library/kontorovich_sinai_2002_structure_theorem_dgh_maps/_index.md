---
name: kontorovich_sinai_2002_structure_theorem_dgh_maps
title: "Kontorovich–Sinai (2002): Structure theorem for (d,g,h)-maps"
desc: |
  A. V. Kontorovich and Ya. G. Sinai (2002), Bull. Braz. Math. Soc. (N.S.)
  33, 213–224, read in its 2006 arXiv posting: the Structure Theorem for
  the (d, g, h)-maps that generalize 3x+1 (Theorem 1.2) and a
  Brownian-motion limit (Theorem 3.2). The second primary source for the
  Structure Theorem that Kontorovich–Lagarias restate, wanted by L135's
  sinai_structure_source lead. PDF read; claims checked, proofs not
  verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:06Z
updated: 2026-10-19T07:38:05Z
---

# Kontorovich–Sinai (2002): Structure theorem for (d,g,h)-maps

[[_index|..]]

***

## Source and access

A. V. Kontorovich and Ya. G. Sinai, *Structure theorem for (d, g, h)-maps*,
Bulletin of the Brazilian Mathematical Society (N.S.) **33** (2002), no. 2,
213–224, DOI [10.1007/s005740200010](https://doi.org/10.1007/s005740200010);
arXiv:math/0601622. The first page's arXiv stamp reads
`arXiv:math/0601622v1 [math.NT] 25 Jan 2006`, so the file read is arXiv's PDF
of version 1 (`https://arxiv.org/pdf/math/0601622v1`), 9 pages whose printed
page numbers 1–9 are the file's pages. The arXiv posting came after the
journal print, which was not compared: theorem labels and page numbers below
are the arXiv text's, and its reference to Sinai's paper reads "(2002),
preprint" (page 9). The arXiv record carries no license field, so arXiv's
assumed license applies (arXiv:math/0601622), every other right reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed page numbers are file pages. The paper extends Sinai's Structure
Theorem and its probabilistic consequences from the 3x+1 map to a family of
maps.

**The setting (pages 1–3).** The (3x+1)-map T(x) = (3x + 1)/2^k, k the
largest exponent leaving an integer, acts on the set Π of positive integers
prime to 6, written 6Z^+ + E with E = {1, 5}; the m-path γ_m(x) = (k_1, ...,
k_m) lists the exponents of the first m steps (page 1). Page 2 paraphrases
Sinai's theorem: the points of Π with a given m-path and residue mod 6 recur
with period 6·2^{k_1+...+k_m}, and their images with period 6·3^m, at the
same parameter p. Its example takes the path (2, 3) and ε = 5: the least
point is 17 = 6(2^5·0 + 2) + 5, the next is 209, and the images are 5 and 59
(page 2), as direct computation confirms (T(17) = 13, T(13) = 5;
T(209) = 157, T(157) = 59). A (d, g, h)-map (page 2) has coprime d and g
with g > d ≥ 2 and an h of period d with x + h(x) ≡ 0 (mod d) and
0 < |h(x)| < g for x prime to d; then T(x) = (gx + h(gx))/d^k, k making the
result prime to d, on the positive integers prime to d and g, and E is the set
of residues in [1, dg] prime to both, of size (d − 1)(g − 1). The print
describes E as the integers "that divide neither d nor g" (page 2), a slip for
those divisible by neither. The 3x+1 map is g = 3, d = 2, h(1) = 1; 3x − 1
takes h(1) = −1 and 5x + 1 takes g = 5.

**Theorem 1.2, the Structure Theorem (page 3).** Given an m-path
(k_1, ..., k_m) and ε ∈ E, with k = k_1 + ... + k_m, there are (d − 1)^m
triples (q^(i), r^(i), δ^(i)) with 0 ≤ q^(i) < d^k, 0 ≤ r^(i) < g^m and
δ^(i) ∈ E such that the x ∈ Π with x ≡ ε (mod dg) and γ_m(x) = (k_1, ...,
k_m) are exactly the numbers dg(d^k p + q^(i)) + ε for p ≥ 0 and
1 ≤ i ≤ (d − 1)^m, and T^m(dg(d^k p + q^(i)) + ε) = dg(g^m p + r^(i)) + δ^(i).
At d = 2 there is one triple: for the 3x+1 map the realizers of a path in a
class ε ∈ {1, 5} are the single progression {6(2^k p + q) + ε : p ≥ 0}, with
least element 6q + ε < 6·2^k, mapped onto {6(3^m p + r) + δ} at the same p.
The proof (pages 3–6) is an induction on m using Lemma 2.1 (page 3), the
uniqueness of quotient and remainder. At m = 1 the new residue's part mod g is
fixed by d^k δ'' ≡ h (mod g), display (2.3), one of the d candidates for δ is
discarded as divisible by d, and q and r come from the Chinese remainder
theorem (page 4). In the step to general m, page 5 writes the congruence as
"δ'' ≡ gδ_{m−1} + h (mod g)" (page 5), although display (2.7) reduced mod g
gives d^{k_m} δ'' ≡ h (mod g), the m = 1 form; for the 3x+1 map the corrected
congruence is δ_m ≡ 2^{k_m} (mod 3), Sinai's display (2.9).

**Brownian motion (pages 6–8).** Definition 3.1 (page 6) measures sets by
natural density relative to Π. Display (3.4) (page 7): the m-path
(k_1, ..., k_m) has density (d − 1)^m/d^k, so under density the k_j are
independent with P(k_j = n) = (d − 1)/d^n, mean d/(d − 1) and variance
d/(d − 1)^2. Theorem 3.2 (page 6): for 0 = t_0 < ... < t_r = 1 and
m_i = ⌊t_i m⌋, the increments of ln T^{m_i}(x), centred by
(m_{i+1} − m_i)(ln g − (d/(d − 1)) ln d) and divided by
√(d m/(d − 1)^2) ln d, converge jointly to independent Gaussians, so the
normalized path tends to Brownian motion with drift ln g − (d/(d − 1)) ln d.
The displayed limit has unit variances, although with the normalization by
√m increment i has variance t_{i+1} − t_i; the Wiener-measure reading in
words is the consistent one. Section 4 (page 8) notes that the drift never
vanishes for coprime d and g, that it is ln 3 − 2 ln 2 < 0 for 3x+1, and that
the result gives another proof that the integers with finite stopping time
have density 1 (Everett 1977, Terras 1976 and 1979).

**How the consumers use it.**
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source/_index|L135's
sinai_structure_source lead]] reads the Structure Theorem through
[[kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias
(2009)]], whose Theorems 5.1 and 5.2 credit this paper as parts one and two of
its Structure Theorem, and lists this paper as a second primary source. Theorem
1.2 at d = 2, g = 3, h = 1 carries both restated statements. Their Theorem
5.1(iii), Σ^(ε)(ρ_1, ..., ρ_k) = {6·2^s·m + n_0 : m ≥ 0} with n_0 < 6·2^s, is
the first clause with n_0 = 6q + ε; their (i), the period 6·2^s, is the page-2
paraphrase; their (ii), each word of sum s met once below 6·2^s, is not
printed here but follows from the single progression. Their Theorem 5.2,
U^(k)(6·2^s m + n_0) = 6(3^k m + r_k) + δ_k with 0 ≤ r_k ≤ 3^k − 1 and
δ_k ∈ {1, 5}, is the second clause; they state it for positive m, while the
print's p ≥ 0 also covers m = 0. Their congruence δ_k ≡ 2^{σ_k} (mod 3),
display (5.7), is not printed here for general m, where the page-5 slip
stands in its place; it is Sinai's (2.9). For the geometric Brownian motion
they cite "Theorem 5 in Kontorovich-Sinai"; the arXiv text has no Theorem 5,
and its Theorem 3.2 is the matching statement. For the lead's upgrade, this
paper prints no q for any path other than the page-2 example; the all-ones
specialization is not printed in either primary source (see
[[sinai_2003_statistical_3x1_problem/_index|Sinai (2003)]] for the m = 1
values it does print). The domain here is the positive integers prime to 6,
as the lead's domain caution says.

**Prospective consumers.**
[[../wiki/research/g0_cycles/difference_lattice_autocorrelation_l135/leads/sinai_structure_source/_index|L135's
sinai_structure_source lead, which wants a printed single-progression realizer
for Part B's run-start separation rider]], and
[[kontorovich_lagarias_2009_stochastic_models/_index|the Kontorovich–Lagarias
card]], whose read-status sentence records the restated Structure Theorem as
attributed to this paper and links this card. Both are prospective:
the lead is open, and no claim consumes the paper.

**Read status: claims checked** — the definitions of the (3x+1)-map, Π and
the m-path (page 1); the page-2 paraphrase and its example; the definition of
(d, g, h)-maps, Π and E (page 2); Theorem 1.2 (page 3), in general and at
d = 2, g = 3, h = 1; display (3.4) (page 7); and the statement of Theorem 3.2
(page 6), all read clause by clause on the page images and compared with
Kontorovich–Lagarias's Theorems 5.1 and 5.2 as recorded above. No proof is
verified: the induction of Section 2 (pages 3–6) and the proof of Theorem 3.2
(pages 6–8) were read as exposition, with the slips recorded above, and
Section 4 was read for this digest. This card extracts no result page.
