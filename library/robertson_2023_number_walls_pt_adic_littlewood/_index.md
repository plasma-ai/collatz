---
name: robertson_2023_number_walls_pt_adic_littlewood
title: "Robertson (2023): Combinatorics on number walls and the P(t)-adic Littlewood conjecture"
desc: |
  Robertson (2023; Mathematika 72, 2026): a counterexample to the t-adic
  Littlewood conjecture yields one for every irreducible P(t), over any
  field (Theorem 1.1.1), and a combinatorial theory of number walls proves
  metric results on t-adic multiplicative approximation. The number-wall
  dictionary the number_wall_certificates leads under L568 and L419 name.
  arXiv v3 held under CC BY 4.0; claims checked, proofs not verified.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-10-19T00:02:07Z
updated: 2026-10-19T02:15:23Z
---

# Robertson (2023): Combinatorics on number walls and the P(t)-adic Littlewood conjecture

[[_index|..]]

[[robertson_2023_number_walls_pt_adic_littlewood/robertson_2023_number_walls_pt_adic_littlewood.pdf|robertson_2023_number_walls_pt_adic_littlewood.pdf]]: ...

***

## Source and access

Steven Robertson, *Combinatorics on number walls and the P(t)-adic Littlewood
conjecture*, arXiv:2307.00955 (2023); published as Mathematika **72** (2026),
no. 1, article e70064, DOI
[10.1112/mtk.70064](https://doi.org/10.1112/mtk.70064), online 12 December
2025, as the Crossref record of the DOI gives it, read 2026-10-19. The held file
is arXiv's PDF of v3: its first page carries the stamp "arXiv:2307.00955v3
[math.NT] 31 Oct 2025", and it was fetched from
`https://arxiv.org/pdf/2307.00955v3`. It has 58 pages numbered 1–58, so file
pages and printed pages agree; every page number below is a page of arXiv v3,
and the journal version was not read. The file prints no license notice. The
arXiv record kept beside it
(`.arxiv/robertson_2023_number_walls_pt_adic_littlewood.json`) names the
Creative Commons Attribution 4.0 license
(`http://creativecommons.org/licenses/by/4.0/`), and the file is held under
that license, with attribution to its author on this card. The Crossref record
lists the same license for the journal's version of record.

## Digest and reading status

**What the paper proves (pages 1–5).** Over the field F_q, a Laurent series in
t^{-1} has absolute value q^{deg}, and for an irreducible P(t) the P(t)-adic
norm of a polynomial N is q^{−d(P)i} with P^i the largest power of P dividing
N. Conjecture 1.0.2, the P(t)-adic Littlewood conjecture (P(t)-LC) of De
Mathan and Teulié (page 3), asserts that the infimum of
|N|·|⟨NΘ⟩|·|N|_{P(t)} over nonzero N ∈ F_q[t] is 0 for every Laurent series
Θ; P(t) = t gives t-LC. Theorem 1.1.1, the transference theorem (page 4): let
K be any field, P(t) ∈ K[t] irreducible of degree d(P), q = |K| for finite K
and q = 2 otherwise, and Θ = Σ_{i≥1} b_i t^{-i}; if the t-adic infimum
(1.1.2) equals q^{−l}, then Θ(P(t)) has P(t)-adic infimum (1.1.3) equal to
q^{−l·d(P)}, so a counterexample to t-LC gives one to P(t)-LC for every
irreducible P(t). Corollary 1.1.2 (page 4): over an infinite field, or a finite
field of characteristic 5 or of characteristic p ≡ 3 (mod 4), P(t)-LC fails for
every irreducible P(t), by Theorem 1.1.1 and the known counterexamples to t-LC.
The metric results take a monotone growth function f. Theorem 1.1.3
(page 4), from Theorem 6.0.1 (page 24): the set of series satisfying t-LC with
growth f has Haar measure 0 or 1 as Σ_k k/f(q^k) converges or diverges (f
non-decreasing in the divergent case). Theorem 1.1.4 (page 5): the set of
counterexamples to t-LC with growth log² has Hausdorff dimension 1.

**The dictionary (pages 5–16).** Theorem 1.1.5 (page 5), adapted from
Theorem 2.2 of the Adiceam–Nesharim–Lunnon paper: for Θ = Σ s_i t^{-i} over
F_q, a natural number l and a positive monotone increasing f, the t-adic infimum
with growth f is at least q^{−l} if and only if, for all m, n ∈ ℕ, the square
portion of side l + ⌊log_q f(q^{m+n})⌋ − 1 with top-left corner in row m and
column m + n + 1 of the number wall of (s_i) is not entirely zero; it is
proved in Section 3.2 (pages 10–11). Taking f constant gives Corollary 3.2.2
(page 11): Θ is a counterexample to t-LC if and only if its number wall has
windows of bounded size. Section 3.1 (pages 8–10) defines the number wall of a
sequence over F_q by Toeplitz determinants (Definition 3.1.2) and quotes the
square-window theorem (Theorem 3.1.3) and the inner-frame theorem (Theorem
3.1.5: four geometric sequences with PS/QR = (−1)^l for a window of side l),
with proofs referred to Lunnon. Section 3.3 (pages 11–16) introduces finite
number walls (Definition 3.3.1), complete, closed and open windows
(Definitions 3.3.2–3.3.4), square portions contained in a window (Definition
3.3.5) and minimal generators (Definition 3.3.7).

**The combinatorial lemmas (Sections 4 and 7).** Section 4 (pages 16–18)
states the counting lemmas that drive Theorems 1.1.3–1.1.4: an open window can
be enlarged by a unique extension of its sequence (Proposition 4.1.1); under
hypotheses on how a square portion's minimal generators overlap the end of the
sequence, the number of extensions whose wall has a window containing that
portion is q^{2m+1−i} (Lemma 4.2.1); the number of length-r sequences over
F_q whose wall has a window containing a given square portion of side l is
q^{r−l} when r > m + n + l (Corollary 4.2.2); with bounds for rectangular zero
portions (Proposition 4.3.2) and pairs of windows (Lemma 4.4.1). Section 7
(pages 29–54) proves them; its base is the Free-Determined Lemma 7.1.2
(page 30): when a finite sequence is extended by one entry, an entry on the new
diagonal of its wall is fixed in advance exactly when the entry above it to the
left is 0, and otherwise it can be made any element of F_q, the choice of one
such entry
fixing the rest of the diagonal. Its proof divides by a nonzero determinant of
the wall. Remark 7.1.4 (page 31) derives from it that t-LC fails over infinite
fields. Sections 5–6 (pages 18–29) build the Cantor set for Theorem 1.1.4 and
prove Theorem 6.0.1.

**How the consumers use it.** Both number_wall_certificates leads cite
Robertson (Mathematika, 2026; arXiv:2307.00955) for a transfer theorem that
induces from a t-counterexample one for every irreducible P(t) over any field
(Theorem 1.1.1, page 4), proved without number walls (page 5), and separately
for the theory/wall/approximation dictionary (Theorem 1.1.5, Corollary 3.2.2
and Section 7). That matches the print. The venue agrees with the Crossref
record, and the dictionary is, in the abstract's words, one that transfers
statements in Diophantine approximation in positive characteristic to
combinatorics on number walls and back. The transfer is proved in Section 2 by
the substitution t ↦ P(t) and a degree count (Lemma 2.0.1); the walls serve the
metric theorems. The leads also say that all of this works over fields, with no
carries: the counterexamples in characteristic p and Robertson's transfer over
any field. That holds as printed: every statement here concerns Laurent series
over a field, and the Free-Determined Lemma divides by nonzero wall entries, the
field operation the L419 lead's NW-CARRY-FRAME obligation must replace.

**Prospective consumers.**
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/_index|L568's
number_wall_certificates lead]] and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates/_index|L419's
copy of it]] record this paper as the frontier beyond the
[[adiceam_nesharim_lunnon_2021_t_adic_littlewood/_index|Adiceam–Nesharim–Lunnon
(2021)]] anchor and would draw on its wall combinatorics to build 2-adic
certificates. Both are open tier-0 leads; neither consumes a theorem of the
paper.

**Read status: claims checked** for Conjecture 1.0.2 with the norms of
pages 3–4, Theorem 1.1.1 with Lemma 2.0.1 (pages 4 and 6), Corollary 1.1.2,
Theorems 1.1.3–1.1.5 (pages 4–5), Definition 3.1.2, Theorems 3.1.3 and 3.1.5
and Corollary 3.2.2 (pages 9–11), Proposition 4.1.1, Lemma 4.2.1, Corollary
4.2.2, Proposition 4.3.2 and Lemma 4.4.1 as stated (pages 16–18), Theorem
6.0.1 (page 24) and Lemma 7.1.2 with Remark 7.1.4 (pages 30–31), all read
clause by clause on the page images and compared with the leads' records above.
Read as exposition, not verified: the proofs of Theorem 1.1.1 (pages 6–8) and
Theorem 1.1.5 (pages 10–11) and the definitions of Section 3.3 (pages 11–16).
Located in the text layer only: the result labels of pages 21–23, 25–28 and
33–58. No result page is extracted.
