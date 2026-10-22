---
name: adiceam_nesharim_lunnon_2021_t_adic_littlewood
title: "Adiceam–Nesharim–Lunnon (2021): On the t-adic Littlewood conjecture"
desc: |
  Adiceam, Nesharim and Lunnon (2021), Duke Math. J. 170: a
  computer-assisted counterexample to the t-adic Littlewood conjecture
  over F_3 (Theorem 1.1; every field of characteristic 3, Corollary 1.2),
  proved by showing that the number wall of the paperfolding sequence is
  an automatic tiling obeying local frame constraints. The anchor and
  certificate format of the number_wall_certificates leads under L568 and
  L419. arXiv v2 read; claims checked, proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:07Z
updated: 2026-10-19T07:38:05Z
---

# Adiceam–Nesharim–Lunnon (2021): On the t-adic Littlewood conjecture

[[_index|..]]

***

## Source and access

Faustin Adiceam, Erez Nesharim and Fred Lunnon, *On the t-adic Littlewood
conjecture*, Duke Mathematical Journal **170** (2021), no. 10, 2371–2419. DOI
[10.1215/00127094-2020-0077](https://doi.org/10.1215/00127094-2020-0077);
volume, issue, pages and DOI as the Crossref record of the DOI gives them, read
2026-10-19. arXiv:1806.04478. The file read is arXiv's PDF of v2: its first
page carries the stamp "arXiv:1806.04478v2 [math.NT] 11 Oct 2020", and it was
fetched from `https://arxiv.org/pdf/1806.04478v2`. It has 36 pages numbered
1–36, so file pages and printed pages agree; every page number below is a page
of arXiv v2, and the journal version was not read. The file prints no license
or copyright notice and carries no download stamp. The arXiv record of
arXiv:1806.04478 names arXiv's non-exclusive distribution license
(`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`), every other right
reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

All 36 pages were read on the page images. The proof is computer-assisted: the
paper reduces the conjecture to the zero pattern of an infinite array of
determinants and certifies that pattern by a finite substitution tiling found
and checked by machine.

**The conjecture and the main result (pages 2–4).** For a field K, a Laurent
series Θ in t^{-1} over K has absolute value |Θ| = 2^{deg Θ} (1.4) and
fractional part ⟨Θ⟩, its part in negative powers of t. The t-adic Littlewood
conjecture of De Mathan and Teulié (t-LC, (1.5), page 3) asserts that the
infimum of |N|·|⟨N t^k Θ⟩| over nonzero N ∈ K[t] and k ≥ 0 is 0 for every Θ;
the paper recalls that it fails over every infinite K. Theorem 1.1 (page 4):
t-LC fails over F_3. With (f_n) the paperfolding sequence of (1.6) (f_n is 0
or 1 as the odd part of n is 1 or 3 modulo 4) read over F_3, the series
Φ = Σ_{n≥1} f_n t^{-n} has that infimum equal to 2^{-4}. Corollary 1.2
(page 4): t-LC fails over every ground field of characteristic 3, by viewing Φ
over F_{3^s}, where its absolute value is unchanged, and citing De Mathan and
Teulié for infinite fields.

**Deficiency (Section 2, pages 4–8).** The section works over any ground field.
Definition 2.1 (page 5): a sequence has deficiency δ ≥ 2 when some δ − 1
nested square Hankel matrices H_Θ(n; l), …, H_Θ(n; l + δ − 2) are all singular
while no δ nested ones are; deficiency 1 when no H_Θ(n; l) is singular; and
unbounded deficiency otherwise. Theorem 2.2 (page 5): Θ satisfies t-LC if and
only if its coefficient sequence has unbounded deficiency, and the sequence has
deficiency δ ≥ 1 if and only if the infimum equals 2^{-δ} (2.3). Remarks 2.4
and 2.5 (pages 7–8) restate deficiency through best-approximation degrees and
continued fractions: (2.3) holds exactly when the largest degree of a partial
quotient in the continued fractions of Θ, tΘ, t²Θ, … is δ. Theorem 2.6
(page 8): the paperfolding sequence has deficiency 4 over F_3, which with
Theorem 2.2 gives Theorem 1.1.

**Number walls (Section 3, pages 9–12).** For a doubly infinite sequence
(θ_n) over a field K, the number wall S_{m,n} is the (m + 1) × (m + 1)
Toeplitz determinant (3.1) for m ≥ 0, with S_{-1,n} = 1 and S_{m,n} = 0 for
m < −1; it vanishes exactly when the corresponding Hankel determinant does
(page 9). Theorem 3.1 (the Desnanot–Jacobi identity
S_{m,n}² = S_{m+1,n}S_{m−1,n} + S_{m,n+1}S_{m,n−1}), Theorem 3.2 (zero
entries fill square windows), Theorem 3.3 (the inner frame of a window of
deficiency δ ≥ 2 is four geometric sequences with ratios P, Q, R, S and
PS/QR = (−1)^{δ−1}), Corollary 3.4 and Theorem 3.5 (a relation on the outer
frame) are quoted, with proofs referred to Lunnon's number-wall paper [31].
Corollary 3.6, the frame constraints (page 11): every entry in a row m > 0 is
given from earlier rows by one of three quotients, the Desnanot–Jacobi quotient
when S_{m−2,n} ≠ 0 and an inner-frame or outer-frame formula otherwise, whose
denominators the print notes are nonzero; conversely, an array that obeys the
recurrence is the number wall of the sequence in its row 0. Page 12 adds that
for a sequence of bounded deficiency δ the constraints are local: an entry
depends on O(δ²) entries of earlier rows, against 2m + 1 entries of row 0 in
(3.1). Section 3.2 extends the paperfolding sequence to all of ℤ by f_0 = 0
and f_{−n} = 1 − f_n, and reads deficiency at least 4 off f_0 = f_1 = f_2 = 0
(page 12).

**The certificate (Sections 4–6, pages 13–28).** Section 4 sets up
k-substitution tilings of ℤ^d, l-codings and codings with an overlap r
(Definitions 4.1–4.10). Lemma 4.12 (page 18) places every pattern of a coded
tiling inside the image of a bounded pattern of the underlying tiling, and
Lemma 4.14 with Corollary 4.15 (pages 19–20) reduces the overlap condition to a
check on a finite region. Theorem 5.1 (page 21): the computed wall segment
−55 ≤ m ≤ 2400, −5220 ≤ n ≤ 5220 over F_3 agrees with a tiling T' = τ'(T),
where T is generated by a 2-substitution φ on 2353 tiles from four prolongable
tiles and τ' is an 8-coding cut from a 13-coding τ that has overlap 5 on the
region [−3, 149] × [−325, 325]. The substitution and the coding are extracted
from the computed segment by the algorithm of Figure 6 (page 23).
Propositions 5.3–5.5 (pages 23–24) rest on computer inspection of data files
the authors publish [33]. Section 6 proves Theorem 6.1 (the overlap holds on all
of T), Theorem 6.2 (zero windows in the rows of non-negative index have side at
most 3), Theorem 6.5 (T' satisfies the frame constraints, which by Lemma 4.12
reduces to patterns of side at most 7), Corollary 6.6 (T' is a number wall of
deficiency 4) and Theorem 6.7 (its row 0 is the paperfolding sequence: on that
row τ'(φ(s)) = ρ(ψ⁴(s)), with ψ and ρ the substitution and coding of
Example 4.6 that generate the sequence, page 28). The appendix (pages 31–33)
describes the Magma program and records that an independent implementation in
Sage confirmed the results.

**Other characteristics (Section 7, pages 28–30).** Question 7.1 asks for the
largest hyperinvertible square matrix over a finite field. Theorem 7.2: the
number wall of the Pagoda sequence over F_3 has only isolated zeros, giving an
infimum 2^{-2}; its proof is described as parallel to that of Theorem 5.1 and
not given. Conjecture 7.3: the paperfolding and Pagoda sequences over F_p have
bounded deficiency 4 and 2 when p ≡ 3 (mod 4) and unbounded deficiency for all
other primes, checked on 3000 × 3000 segments for p ≤ 101. Over F_2 both
series are quadratic, so t-LC holds for them.

**How the consumers use it.** Both number_wall_certificates leads cite the
paper as the published anchor of a certificate format and record the venue as
Duke Math. J. 170 (2021), 2371–2419, with DOI 10.1215/00127094-2020-0077,
which is what the Crossref record gives. Their sentence that t-LC is refuted
over every ground field of characteristic 3 is Corollary 1.2. Their
"paperfolding-generated Laurent series whose weighted windowed approximations
are uniformly repelled" is their gloss of Theorem 1.1: the infimum is 2^{-4}, so
|N|·|⟨N t^k Φ⟩| ≥ 2^{-4} for every nonzero N and every k ≥ 0. Their "lattice of
Hankel determinants" is the print's wall of Toeplitz determinants, which has the
same zeros (page 9). Their finite, local, machine-checkable certificate is the
2353-tile substitution with its coding and overlap, checked on finite regions
through Corollary 4.15 and Lemma 4.12 with published data. They say the
wall's two-dimensional substitution is extracted by computer from a computed
wall segment (Theorem 5.1) and meets the paperfolding substitution only on
row 0 (Theorem 6.7), which matches the print: it is not derived from the
paperfolding substitution and meets it through ψ⁴ (page 28). The L419 copy's
parenthetical (the wall is
a two-dimensional automatic tiling satisfying finitely many local frame
constraints) is the abstract's statement and Corollary 6.6. Its remark that the
known frame identities are field identities matches the print: Corollary 3.6 is
stated over a ground field and divides by frame entries that are nonzero; the
paper says nothing about rings with zero divisors or carries, so the
NW-CARRY-FRAME, NW-RUNG-SUB and NW-TO-WCM obligations are the lead's own. The
remark that Hankel nonvanishing controls Padé approximation agrees with
Remarks 2.4–2.5; the leads' claim that this is the only located statement of
its shape in the literature is their survey's, not the print's.

**Prospective consumers.**
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/_index|L568's
number_wall_certificates lead]] proposes recasting the windowed coset-minimum
bound as nonvanishing of a lattice of 2-adic Hankel determinants of −b/D,
certified the way this paper certifies the paperfolding wall;
[[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/number_wall_certificates/_index|L419's
copy of the lead]] names the three bridge obligations and the first test. Both
are open leads at tier 0: they consume no theorem of the paper, only its
certificate format, and the model gap between characteristic 3 and the
integers is theirs to close. The
[[robertson_2023_number_walls_pt_adic_littlewood/_index|Robertson (2023)]]
card holds the number-wall combinatorics the leads name beside this anchor.

**Read status: claims checked** for t-LC as posed with (1.4) and (1.5)
(pages 2–3), Theorem 1.1 and Corollary 1.2 (page 4), Definition 2.1 and
Theorem 2.2 (page 5), Remarks 2.4–2.5 (pages 7–8), Theorem 2.6 (page 8), the
number-wall definition (3.1) and Theorems 3.1–3.5 with Corollaries 3.4 and 3.6
as stated (pages 9–11), the locality remark and the deficiency-4 lower bound
(page 12), Theorem 5.1 (page 21), Propositions 5.3–5.5 (pages 23–24),
Theorems 6.1, 6.2, 6.5 and 6.7 and Corollary 6.6 as stated (pages 25–28), all
read clause by clause on the page images and compared with the leads' records
above. Read as exposition, not verified: the proofs of Theorem 2.2 and Lemma
2.3 (pages 5–7), the tiling lemmas of Section 4 and the proofs of Section 6;
Theorems 3.1–3.5 are proved in [31], not here. The computer verification behind
Theorem 5.1 and Propositions 5.3–5.5 was not rerun. No result page is
extracted.
