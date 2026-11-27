---
name: everett_1977_iteration
title: "Everett (1977): Iteration of the number-theoretic function"
desc: |
  Everett (1977), Adv. Math. 25, 42–45, on the shortcut map: Theorem 1
  (page 43) is the finite parity-vector bijection with the affine form of
  the N-th iterate along a residue class; Theorem 2 (page 45) gives natural
  density one to the integers with some iterate below the start. Publisher's
  open-archive PDF read; Theorem 1, its Corollary and Theorem 2 claims
  checked on the page images; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-31T20:58:55Z
---

# Everett (1977): Iteration of the number-theoretic function

[[_index|..]]

***

C. J. Everett, *Iteration of the number-theoretic function f(2n)=n,
f(2n+1)=3n+2*, Advances in Mathematics **25**(1) (July 1977), 42–45,
[DOI 10.1016/0001-8708(77)90087-1](https://doi.org/10.1016/0001-8708(77)90087-1).
The [publisher record](https://www.sciencedirect.com/science/article/pii/0001870877900871)
provides the citation and abstract and advertises an open-archive PDF under an
Elsevier user license. No separate deposited version was inspected.

The copy read is the publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0001870877900871/pdf` (the
article's open-archive PDF link on ScienceDirect, whose per-request query
string is not recorded). It has 4 PDF pages carrying the
printed pages 42–45, a 2003 Acrobat Capture scan with an OCR text layer that
garbles the displays; the first page prints the running head "ADVANCES IN
MATHEMATICS 25, 42-45 (1977)", the author's affiliation at the Los Alamos
Scientific Laboratory, and "Copyright © 1977 by Academic Press, Inc. All rights
of reproduction in any form reserved.", with no license notice. The copy read
was `everett_1977_iteration.pdf` (186,114 bytes).

No redistribution permission is inferred from the open-archive label.

## Digest and reading status

**Read status: claims checked** for Theorem 1 (page 43), its Corollary
(page 44) and Theorem 2 (page 45), together with the definitions they depend
on: the map, display (1), and the iterate sequence, display (2), on page 42;
the parity sequence, display (3), on pages 42–43; and the counting function
A(M) on page 44. Every clause was read on the page images of the file,
whose file pages 1–4 carry the printed pages 42–45 (the text layer garbles
every display, so it was not relied on). The proofs are not verified: the
induction that proves Theorem 1 (pages 43–44) was not checked, and the
counting argument for Theorem 2 (pages 44–45) was read only far enough to
locate the constants named below. The paper's single reference, Uspensky
(1937) for the probability inequality it uses, is not held. No result page is
extracted; the statements below are the canonical corpus record of both
theorems.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Setting (pages 42–43).** The paper iterates f(m) = m/2 for even m and
f(m) = (3m+1)/2 for odd m, display (1) on page 42, which is the title's
f(2n) = n, f(2n+1) = 3n+2 and the corpus's shortcut map T; every step
includes exactly one halving. Every integer m ≥ 0 gives the iterate sequence
m_n = f^n(m), display (2), and the parity sequence x_0, x_1, x_2, ...,
display (3), with x_n = 0 when m_n is even and x_n = 1 when it is odd, so x_0
is the parity of m itself. A finite 0-1 vector is called a "diadic sequence"
(page 43). Page 43 notes that the all-zero sequence belongs to m = 0 alone,
that the parity sequence of m ends in the repeating tail 1, 0, 1, 0, ...
exactly when some iterate equals 1, and recasts the page-42 conjecture that
every m ≥ 1 has an iterate equal to 1 as the statement that every nonzero
parity sequence ends in that tail; the paper leaves it open.

**Theorem 1 (page 43) and its Corollary (page 44).** For every N ≥ 1 and
every 0-1 vector (x_0, ..., x_{N−1}), exactly one integer m with
0 ≤ m < 2^N has that vector as the first N terms of its parity sequence.
Writing a for that integer, the integers whose parity sequence begins with the
vector are exactly m = a + 2^N Q for Q = 0, 1, 2, ..., and their N-th iterates
are m_N = b + 3^X Q, where b = f^N(a) satisfies 0 ≤ b < 3^X and X is the
number of ones in the vector (display (4)). It follows that distinct integers
have distinct infinite parity sequences. The Corollary restates the finite
part as a bijection between the positive integers m ≤ 2^N and the 2^N vectors
of length N (the integer 2^N takes over the all-zero vector from m = 0). This
is the residue coding that
[[terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2
and Corollary 1.3]] state as equality of length-k parity vectors exactly for
integers congruent modulo 2^k; Everett's form adds the affine law of the N-th
iterate along a residue class, T^N(a + 2^N Q) = T^N(a) + 3^X Q, which is the
corpus's cylinder identity. The paper stays at finite N: the 2-adic limit and
the conjugacy belong to
[[lagarias_1985_generalizations/_index|Lagarias (1985)]] and
[[bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias
(1996)]], not to this text.

**Theorem 2 (page 45).** Let A(M) count the positive integers m ≤ M with
some iterate f^k(m) < m (page 44; k ≥ 1 is implicit, the zeroth iterate being
m itself). Theorem 2 states that, for the map of display (1),
A(M)/M → 1 as M → ∞, and that this limit is what its own phrase

> "almost every" (page 45, printed in quotation marks in the theorem)

means. Equivalently, the set of positive integers whose shortcut-map stopping
time (the least k ≥ 1 with T^k(m) < m) is infinite has natural density zero:
its count up to M is M − A(M) = o(M). The conclusion is descent below the
start, not arrival at 1 and not finite total stopping time. The paper never
uses the words stopping time, gives no distribution of the descent time and
no descent below any threshold other than the start, and proves nothing about
any individual integer;
[[terras_1976_stopping_time_problem/theorems_1_11_and_1_17|Terras's
Theorems 1.11 and 1.17]] carry the per-step tail limits that this theorem
does not state.

**The argument in outline (pages 44–45; not verified).** For M = 2^N the
Corollary identifies the positive integers m ≤ 2^N with the length-N vectors.
An even step halves the iterate; an odd step from m_n = 2Q + 1 > 1 multiplies
it by (3Q+2)/(2Q+1) ≤ 5/3. A vector whose number X of ones satisfies X/N < L,
with L = log 2/log(10/3) (display (7) and the definitions after display (5),
page 44), forces (1/2)^{N−X} (5/3)^X < 1. Page 45 splits the positive
integers up to 2^N carrying such a vector, other than m = 1, into two cases:
those whose iterates m_0, ..., m_{N−1} all exceed 1 have m_N < m by the ratio
bounds, and the rest have some m_n = 1 < m with n ≤ N − 1. The share of
vectors with |X/N − 1/2| ≥ ε = L − 1/2 is at most 1/(4ε²N), display (6). The
print derives display (6) from a probability inequality it does not name,
citing only its Ref. 1 (Uspensky 1937, p. 209); the bound is Chebyshev's
inequality for the number of ones in a uniformly random 0-1 vector, an
identification made here. Display (6) gives A(2^N)/2^N → 1, display (9);
displays (10)–(12) interpolate between consecutive powers of two. The
threshold the paper actually uses is L = log 2/log(10/3) ≈ 0.5757, the cutoff
that the crude bound 5/3 yields; the sharper log 2/log 3 ≈ 0.6309 that a 3/2
multiplier would give does not appear in the paper.

**Corpus uses.** Two statements are consumed, each at statement level and
none as a proof dependency.

- Theorem 2 is the finite-descent density result that
  [[reading_routes|the ensemble-theorem reading route]],
  [[collatz_stochastic_models|the stochastic-models shelf]] and
  [[collatz|the Collatz shelf's density-and-stopping interface]] send
  a reader to Terras and Everett for; the print agrees with that reading
  (descent below the start, natural density one).
  [[../wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index|L9's orbit-minimum
  bridge]] names it, in its significance paragraph and its proof page's
  Remark 1, as natural density zero for the integers with
  sigma_T = infinity, where L9 defines sigma_T(n) as the least k ≥ 1 with
  T^k(n) < n; the print's A(M) counts exactly the complement of that set
  up to M, so the transcription agrees, and L9 records it as context rather
  than a dependency. The
  [[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds
  door]] carries the same reading.
  [[../wiki/theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] cites
  "density-1 finite stopping time" as a comparison only, and
  [[../wiki/theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71]], L49 and the
  wall index name the "Terras/Everett/Korec" grade of counting input without
  consuming this text.
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/_index|L315's
  coset-minimum lead]] credits the density-one result to Terras ("the
  density-one result also Everett 1977"): the print proves that density
  statement but never names or defines a stopping time.
- Theorem 1 with its Corollary is the finite parity-vector bijection that
  [[../wiki/theory/g1_tower/L600_post_tape_universality/_index|L600's dictionary]]
  (the map from x mod 2^H to the parities of T^j x for j < H is a bijection
  on Z/2^H),
  [[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601's cylinder
  identity]],
  [[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|the
  tape_weld_dichotomy lead's Lemma 0]],
  [[../wiki/research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/_index|the
  whole_history_weld_escape lead's exact geometric law]] and
  [[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the
  corner window's p-adic depth wall]] (which cites the journal, volume and
  pages as printed) cite as classical "Terras/Everett", and that many
  research pages name as the "Terras/Everett lineage" of parity-vector
  machinery. Theorem 1 supports each of these at the finite level: one
  residue class modulo 2^N per length-N word, every word realized, and the
  affine form of the N-th iterate.
  [[../wiki/theory/g1_tower/L379_break_rewrite_dissolved/_proof|L379's
  LEMMA L-dagger, the realization of anchor words with prescribed
  deficits, is Theorem 1 with its affine iterate law read in anchor
  coordinates]] (section 7 of that proof); L379 cites the theorem for
  attribution only and proves the lemma itself, so it is not a consumer.
  [[../wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's
  finite-prefix census]],
  [[../wiki/theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429's
  ordinary sources]] and
  [[../wiki/theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778's
  realizer lifts]] re-derive the finite bijection in their own proofs and
  credit this theorem, with Terras's, for attribution only, so none of them
  is a consumer.
  [[../wiki/theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582's
  survey debt]] lists this paper among the parity-vector completion
  literature: the paper contains no completion-to-a-power-of-two
  construction, no primitive-root congruence and nothing about a realizer
  reaching 1; its entire content is Theorem 1, the Corollary and Theorem 2.

**Consumers against the print.** Each item compares a consumer's reading
with the print.

1. [[../wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|L607's
   derivation]] and its derivation page credit the classical odd-density
   accounting to "Terras 1976; Everett 1977", name Everett's printed
   threshold log 2/log(10/3), page 44, display (7), and credit the
   log 2/log 3 cutoff they use, the 3/2-multiplier cutoff, to neither
   paper; that agrees with the print, which has no log 2/log 3. The
   [[../wiki/research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy
   route]] credits the same accounting to both papers without naming a
   constant.
2. L32's design note describes the "Terras/Everett counting mechanism" as
   consuming a two-branch multiplier with additive error and equidistribution
   of words at depth up to (1/2) log_2 N. Everett's count uses the exact
   bijection at full depth N for M = 2^N and a deterministic ratio bound 5/3
   with no error term, valid only while the iterate exceeds 1. L32 describes
   its own axioms, not this statement; the note is recorded so that the label
   is not read as a transcription.
3. L9's hook to this card reads "its Theorem 2 claims checked at page 45",
   in agreement with the read status above.
4. L582 cites the title with the hyphen of "number-theoretic", as the print
   hyphenates "Number-Theoretic" in the title and the running heads.

**Unread.** The proof of Theorem 1 (pages 43–44) and the proof of Theorem 2
(pages 44–45) are not verified; the four pages contain nothing else, and the
one cited work, Uspensky (1937), is not held.
