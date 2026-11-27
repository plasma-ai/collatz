---
name: el_jaouhari_2026_applegate_lagarias_conjecture_a
title: 'El Jaouhari (2026): a proof of the Applegate–Lagarias Conjecture A and the 3x+1 growth exponent conjecture'
desc: |
  Zenodo preprint, version 1 of September 28, 2026: for every integer a not
  divisible by 3, pi_a(x) >= c_a x for every real x >= |a| (Applegate and
  Lagarias's Conjecture A), so log pi_a(x)/log x -> 1. Positive targets come
  from Mazur's predecessor-density theorem; negative ones from a new 3x - 1
  analogue argued by porting Mazur's argument. Lean development on
  v4.30.0-rc2, not built here. Statements checked; proof not verified here.
tags: []
sources:
- Naoufal El Jaouhari, A proof of the Applegate–Lagarias Conjecture A and the
  3x+1 growth exponent conjecture, preprint, version 1, September 28, 2026,
  Zenodo, doi:10.5281/zenodo.23025918, 15 pages.
license: CC-BY-4.0
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T14:39:13Z
---

# El Jaouhari (2026): a proof of the Applegate–Lagarias Conjecture A and the 3x+1 growth exponent conjecture

[[_index|..]]

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization|formalization]]: The repository's statements of Theorems A, B and C, read with its audit
file, the vendored Mazur packages, the Lean v4.30.0-rc2 pin, which lies in
the range of the kernel defect disclosed on 2026-08-02, and the author's
reported checks; the corpus has not built, replayed or adapted it.

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|theorem_a]]: For every integer a with 3 not dividing a there is c_a > 0 such that, for
every real x >= |a|, at least c_a x integers n with |n| <= x have a
shortcut-map orbit that reaches a. Positive targets from Mazur's theorem,
negative ones from Theorem C; constants ineffective.

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_b|theorem_b]]: For every integer a with 3 not dividing a, log pi_a(x)/log x tends to 1, so
the upper and lower growth exponents are both 1, the Kontorovich–Lagarias
growth exponent conjecture; a squeeze between Theorem A and the trivial
bound pi_a(x) <= 2x + 1.

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|theorem_c]]: For every integer a >= 1 with 3 not dividing a, the positive m whose orbit
under the 3x - 1 map (m/2 for even m, 3m - 1 for odd m) reaches a have
positive lower natural density: Mazur's predecessor-density argument rerun
with the sign changed, the paper's one new theorem.

***

## Source and access

Naoufal El Jaouhari, *A proof of the Applegate–Lagarias Conjecture A and the
3x + 1 growth exponent conjecture*, preprint, version 1, 15 pages; its first
page prints "Date: September 2026" and its last page "Version 1,
28 September 2026". The edition read is the PDF that the Zenodo record
https://doi.org/10.5281/zenodo.23025918 serves,
`applegate-lagarias-conjecture-a-proof.pdf`, at
https://zenodo.org/api/records/23025918/files/applegate-lagarias-conjecture-a-proof.pdf/content;
the record's source archive was not read. The record, read 2026-11-25, was
created at 2026-09-28T23:52:58Z, gives the publication date 2026-09-29, is
the only version under the concept DOI 10.5281/zenodo.23025917, and names
the Creative Commons Attribution 4.0 license (`cc-by-4.0`), the term
recorded here; the PDF prints no terms. File pages 1–15 carry printed pages
1–15; every page number on this card and its result pages is both.

The Lean 4 development is the repository https://github.com/neljaouh/ConjectureA,
whose own files are under the Apache License 2.0;
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization|the
formalization page]] records what was read there.

No file of this source is held. The CC BY 4.0 license that the Zenodo
record states is open, but no file is held, and the card cites the edition
it names above.

Standing: an unrefereed preprint by an independent researcher. It states
that generative AI (Anthropic's Claude) was used extensively to develop the
Lean formalization of Theorem C and of the reductions and to draft the
manuscript, and that neither its account of Theorem C nor the
human-readable proof of the imported theorem has been refereed (page 13).

## Digest and reading status

**Read status: claims checked.** Read clause by clause against the PDF's
page images: display (1), Conjecture 1.1 and Theorems A, B and C, with
Conjecture 1.2 and the table of Section 1.3 (pages 1–2). Sections 2–10 and
Appendix A (pages 4–14) were read in the text layer, the proofs included,
and not verified. Conjecture A was also read on the page image of page 411
of [[applegate_lagarias_1995_density_bounds_1/_index|Applegate and
Lagarias's part I]], and the growth-exponent conjecture on the page image of
page 17 of [[kontorovich_lagarias_2009_stochastic_models/_index|the
Kontorovich–Lagarias survey]]. The formal statements were compared with the
repository as the formalization page records. No proof was checked and no
Lean was built or run here.

**Results.**

- [[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|Theorem A]]
  (page 2): for every a ∈ ℤ with 3 ∤ a there is c_a > 0 with π_a(x) ≥ c_a x
  for every real x ≥ |a|, Applegate and Lagarias's Conjecture A.
- [[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_b|Theorem B]]
  (page 2): log π_a(x)/log x → 1 for every such a.
- [[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|Theorem C]]
  (page 2): for every integer a ≥ 1 with 3 ∤ a, the positive starts whose
  3x − 1 orbit reaches a have positive lower natural density.

**What is imported and what is new.** The only imported result is the
paper's Theorem 2.2,
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
Theorem 1.1]]: the positive ordinary-map predecessors of each positive target
not divisible by 3 have positive lower density. The paper takes it on the
strength of its formal proof, which it replayed (page 4). Four gaps separate
it from Conjecture A (table, page 2): the shortcut map, which the paper
closes by the mod-6 bridge Mazur's display (1.3) already gives; negative
targets; starts of either sign; and the threshold x ≥ |a| for every real x,
which it closes by the target counting itself. By the paper's account only
negative targets need new mathematics. T on the negative integers is
conjugate, by m ↦ −m, to the 3x − 1 map on the positive integers
(Lemma 5.1), for which no density theorem was available, and Theorem C
states one, with a proof that reruns Mazur's argument with the sign changed.
Theorem B is a squeeze from Theorem A.

**Limits.** The constants are ineffective: for positive targets the witness
is Mazur's 3/(256 R 3^m) with an existential seed R, and the threshold step
replaces it by 1/(X_0 + 1) with X_0 of tower type (Section 9.1, page 12).
No bound of the form c/|a| is given, and none uniform in a can hold, since
π_100(100) = 1 (page 12). Nothing is claimed about the 3x + 1 conjecture
itself (page 13), and the paper names Applegate and Lagarias's Conjectures
B and C as out of reach of its method (page 13).

**Bearing on the corpus.** Prospective only; no corpus page consumes the
paper. For positive targets it adds nothing to
[[mazur_2026_positive_lower_density_predecessors/_index|Mazur's
predecessor-density card]]: no clock, no effective constant, no further
target. It claims Conjecture A of
[[applegate_lagarias_1995_density_bounds_1/_index|Applegate and Lagarias's
part I]], whose card extracts only Theorem 1.2, and Conjecture 2.1 of
[[kontorovich_lagarias_2009_stochastic_models/_index|the
Kontorovich–Lagarias survey]], on the strength of Mazur's unrefereed theorem
and its own unrefereed Theorem C.
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|The
claim page on the Collatz conjecture]] records the result as an unrefereed
partial claim.
