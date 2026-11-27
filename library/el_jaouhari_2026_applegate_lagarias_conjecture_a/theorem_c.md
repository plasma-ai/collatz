---
name: el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c
title: 'Theorem C: positive lower density of 3x − 1 predecessors'
desc: |
  For every integer a >= 1 with 3 not dividing a, the positive m whose orbit
  under the 3x - 1 map (m/2 for even m, 3m - 1 for odd m) reaches a have
  positive lower natural density: Mazur's predecessor-density argument rerun
  with the sign changed, the paper's one new theorem.
tags: []
sources:
- Naoufal El Jaouhari, A proof of the Applegate–Lagarias Conjecture A and the
  3x+1 growth exponent conjecture, version 1, Theorem C, Section 3 (Lemmas
  3.1, 3.2, 3.4, 3.5 and 3.7, Corollaries 3.3 and 3.6, Remark 3.8).
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T05:12:37Z
---

# Theorem C: positive lower density of 3x − 1 predecessors

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/_index|Source digest]]

***

## Statement

Let C_−(m) = m/2 for even m and 3m − 1 for odd m on the positive integers,
which it preserves. A set A of positive integers has positive lower density
when there are c > 0 and X_0 with #{n ∈ A : n < X} ≥ cX for every integer
X ≥ X_0 (Section 2.1, page 4).

**Theorem C** (page 2). For every integer a ≥ 1 with 3 ∤ a, the set
{m ≥ 1 : C_−^k(m) = a for some k ≥ 0} has positive lower natural density.

The proof (page 9) gives the constants c_a^− = 9/(4096 E R 3^m) and
X_a = 64(H + 1), with m = 1408RC + 1, R a seed, C the mixing coefficient
of the preceding Mazur paper, H a height fixed by one generation of the
construction, and E < 1 + 5 · 10^{−50} the absolute constant of Lemma 3.5;
as for 3x + 1, the seed is existential and the constants are not effective.
The cycles of the 3x − 1 map on the positive integers play no role (page 8).

## How the argument changes sign

The theorem reruns the five steps of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
Theorem 1.1]] (seeds, a residue-weighted inverse-path mass, distinct
sources, removal of the residue weight, counting) for the 3x − 1 Syracuse
map, reusing every sign-independent estimate of the two Mazur papers and
replacing the four places where the sign of the ±1 enters (Section 2.4,
page 5):

- **Exact words and residues** (Lemmas 3.1 and 3.2, Corollary 3.3). For
  3x − 1 a word w of valuations is exact at the root R exactly when
  2^{A(w)} R ≡ −B_w (mod 3^d), the 3x + 1 condition at −R; negating
  residues carries every residue statement of the 3x + 1 construction over,
  with the same reference law evaluated at the negated residue.
- **The charge inequality** (Lemma 3.4, Lemma 3.5, Corollary 3.6). For
  3x + 1 a source x_w of weight ω(w) satisfies x_w ω(w) ≤ R; for 3x − 1 the
  inequality reverses. For a word selected at scale b ≥ 200 with R ≥ 16^b,
  x_w ω(w) ≤ (1 + 3(9/16)^b) R, and since the scales grow by at least 2 per
  generation from b_0 = 2^80, the product of the per-generation excesses is
  at most E < 1 + 5 · 10^{−50}, uniformly in the number of generations; the
  paper explains that a fixed loss per generation would destroy the
  uniformity in the scale X.
- **Seeds** (Lemma 3.7). R_k = ((3r_0 − 1)4^k + 1)/3 with r_0 =
  (2^e a + 1)/3, e ∈ {1, 2} chosen with 2^e a ≡ −1 (mod 3), satisfy
  3R_k − 1 = 2^{2k+e} a and run through every residue class modulo 3^q, and
  those with k ≥ 1 share one Syracuse image, so Mazur's no-return lemma makes
  all large R_k non-returning.
- **Surviving mass and window.** The mark stays at least 95/256 ≥ 1/4 at
  late generations instead of 175/256, and terminal sources lie in
  [X, 64X) instead of [X, 32X), which costs the factors in the constants
  above.

## Proof and read status

**Read status: claims checked; proof not verified here.** The statement was
read on the page image of page 2 and Section 3 (pages 5–9) in the text layer,
the proofs of Lemmas 3.1, 3.2, 3.4 and 3.5 included; nothing was verified,
and in particular the paper's claim that every sign-independent estimate of
the Mazur papers carries over unchanged, with each majorant multiplied by
at most E, is not checked here. The formal statement
`ThreeXMinusOne.predecessors_positive_lower_density` is recorded on
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization|the
formalization page]]; by Remark 3.8 (page 9) its proof does not invoke
Mazur's theorem, which the author reports a dependency walk confirms.

## Corpus use

No corpus page consumes the theorem. Through the conjugacy m ↦ −m it is the
negative-target half of
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|Theorem A]];
it concerns the 3x − 1 map, which
[[../wiki/problems/collatz/collatz_conjecture/_index|the Collatz conjecture
problem]] does not ask about.
