---
name: library/baranwal_2020_ostrowski_decision_algorithms_slides
title: "Baranwal (2020): Decision Algorithms for Ostrowski-Automatic Sequences (slides)"
desc: |
  Aseem Baranwal, *Decision Algorithms for Ostrowski-Automatic Sequences*,
  a 47-frame slide deck (University of Waterloo, supervised by Jeffrey
  Shallit; PDF dated 30 July 2020) on the project published as
  Baranwal–Schaeffer–Shallit (2021) and as Baranwal's MMath thesis of the
  same title, held and carded separately; the paper is not held. States
  the nine-state Ostrowski adder and three word-combinatorics applications.
  Author's file held; claims checked, proofs not verified.
tags: []
sources: []
license: unstated
created: 2026-09-22T05:58:28Z
updated: 2026-09-22T05:58:46Z
---

# Baranwal (2020): Decision Algorithms for Ostrowski-Automatic Sequences (slides)

[[library/_index|..]]

[[library/baranwal_2020_ostrowski_decision_algorithms_slides/baranwal_2020_ostrowski_decision_algorithms_slides.pdf|baranwal_2020_ostrowski_decision_algorithms_slides.pdf]]: ...

***

## Source and access

The held file is the slide deck posted at
`https://aseemrb.me/assets/pdf/Ostrowski-Decision-Algorithms.pdf` on the
author's page, fetched 2026-09-21: 123 PDF pages in slide format (128 mm by
96 mm), the overlays of 47 numbered frames ("1/47" to "47/47"), with a text
layer. The title frame reads "Decision Algorithms for Ostrowski-Automatic
Sequences, Aseem Baranwal, Supervised by Jeffrey Shallit, School of Computer
Science, University of Waterloo", and the PDF's creation date is 30 July
2020. It is not Baranwal's MMath thesis of the same title (University of
Waterloo, 2020), which is held and carded at
[[library/baranwal_2020_ostrowski_decision_algorithms_thesis/_index|Baranwal (2020, thesis)]],
and not the Theoretical Computer Science paper. No license notice is
printed. Held as
[baranwal_2020_ostrowski_decision_algorithms_slides.pdf](baranwal_2020_ostrowski_decision_algorithms_slides.pdf):
915,781 bytes, SHA-256
`cd95b40a706153c5a108d85e1cea8c2f14cd8b6ed098c4e93e9e3d189a03c38c`. The
slides have no publisher and no terms page; the term is unstated.

## Digest and reading status

The deck is the author's talk on the project of the held
[[library/baranwal_2020_ostrowski_decision_algorithms_thesis/_index|Baranwal (2020, thesis)]]
and of the unheld
[[library/baranwal_schaeffer_shallit_2021_ostrowski_automatic/_index|Baranwal–Schaeffer–Shallit (2021)]]
paper. Frames are cited below by their printed number, with the file page of
the frame's complete overlay in parentheses: a frame built up in steps
occupies several file pages, and the last of them carries all of its text.
Frame 2 (file page 3) states the aim: extend k-automatic sequences to
Ostrowski-automatic sequences, and decide by computation certain
combinatorial and enumeration questions about them that can be expressed as
first-order predicates. The deck states its results in the register of a
talk: its one theorem on the adder is unnumbered, its applications are stated
as a theorem, a claim and Walnut outputs, and its proof frames are sketches.
A slide deck is not a statement of record; any result wanted from this
project should be cited to the thesis or the paper, and the correspondence
between the deck's statements and the thesis's numbered theorems (the thesis
card places the adder's transition law at Theorem 2.2, Theorem 2.1 being the
recognizer of canonical representations) has not been checked here.

**Conventions and definitions (frames 3–7).** A numeration system is a
triple (Σ, L, f_N) of a finite alphabet Σ, a language L ⊆ Σ* and an onto
map f_N from Σ* to the natural numbers; a word w ∈ L represents N when
f_N(w) = N, written [w]_N (frame 3, file page 9). For a real
α = [d_0; d_1, d_2, ...] the convergents p_n/q_n follow p_0 = d_0,
p_1 = d_1 d_0 + 1, p_n = d_n p_{n−1} + p_{n−2} and q_0 = 1, q_1 = d_1,
q_n = d_n q_{n−1} + q_{n−2} (frame 5, file page 17). The Ostrowski
numeration system of an irrational α writes an integer as
[a_{k−1} ··· a_0]_α = Σ_i a_i q_i, most significant digit first; the
representation is canonical when 0 ≤ a_0 < d_1, 0 ≤ a_i ≤ d_{i+1} for
i ≥ 1, and, for i ≥ 1, a_i = d_{i+1} forces a_{i−1} = 0 (frame 6, file
page 20). The deck writes its bases as α = [0; d_1, d_2, ...], so 0 < α < 1;
its worked examples are 1/φ² = [0; 2, 1̄], with q_i = 1, 2, 3, 5, 8, ..., and
2 − √3 = [0; 3, 1̄, 2̄], with q_i = 1, 3, 4, 11, 15, 41, .... A sequence
a = (a_n)_{n≥0} is automatic when some DFAO M and numeration system N give
M([n]_N) = a[n] (frame 7, file page 22); an Ostrowski-automatic sequence
is this definition with N an Ostrowski system, and no frame defines the
title notion separately.

**Decidability (frame 8, file page 24).** Theorem 1 states that an algorithm
decides the truth of any proposition whose only ingredients are the two
quantifiers, addition, subtraction, comparisons, logical connectives and
indexing into any number of automatic sequences. As printed the theorem names
no numeration system; the frame's surrounding text supplies the scope.
Schaeffer and Shallit (2012) established it for k-automatic sequences,
Mousavi implemented the procedures in Walnut (2016), and the deck's
contribution is the adder that brings Ostrowski-automatic sequences under the
same procedure. The thesis card records that the thesis numbers this result
Theorem 1.3 and calls it not new; that correspondence was not compared here.

**The adder (frames 11–19, file pages 33–55).** Given α = [0; d_1, d_2, ...]
and three representations x = x_{k−1} ··· x_0, y and z of one length, set
w_i = z_i − (x_i + y_i) for 0 ≤ i < k. The adder reads the pair (d, w),
printed without indices (the Main Theorem below pairs w_{i−1} with d_i),
most significant digit first, so the partial quotients are an input beside
the digit differences, and its states are labelled (r, s). It accepts the
suffix w_{i−1} ··· w_0 from state (r, s) exactly when Σ_{0≤j<i} q_j w_j = r
q_{i−1} + s q_i, and a valid addition starts from (0, 0) (frame 11, file page
33). The Main Theorem (frame 13, file page 36) says that, on an input of
length i from state (r, s), the "meaningful transitions" (the deck's phrase,
frame 13) read w_{i−1} = r + s d_i − t and lead to (s, t), with r, s, t ∈
{−1, 0, 1}; the proof frames close with the transition function δ((r, s), r +
s d_i − t) = (s, t) for all r, s, t ∈ {−1, 0, 1} (frame 18, file page 50).
Figure 3 (frame 12, file page 34) draws the nine states and double-circles
the three with s = 0. The proof sketch (frames 14–18) bounds the sum of the
remaining input by −2 q_{i−1} + 2 ≤ Σ_{0≤j<i−1} q_j w_j ≤ q_{i−1} − 1,
derives the upper bound w_{i−1} ≤ r + s d_i + 1 in the two cases s = 1 and
s ∈ {−1, 0} and the lower bound w_{i−1} ≥ r + s d_i − 1 uniformly; it was not
verified here. Frame 19 (file page 55) restricts the Walnut implementation to
quadratic irrational α: Walnut's adders read three inputs, and a quadratic
irrational has an ultimately periodic continued fraction, so the partial
quotients need not be a fourth input. The command `ost fib [0 2] [1];` builds
the Fibonacci system, α = 1/φ², from preperiod 0, 2 and period 1, and frame
47 (file page 123) lists the four-input adder that reads the partial
quotients in parallel, and higher-order recurrences q_i = Σ_{i−n≤j<i} a_j
q_j, as further directions.

**Applications (frames 20–46).** Frame 20 (file page 56) lists four
problems in combinatorics on words; the frames that follow treat the first
three, and the fourth, properties of Lucas words, has no frame of its own.

- *Repetition threshold for balanced words* (frames 21–27, file pages
  59–71). A word is balanced when every pair of equal-length factors u, v
  has ||u|_a − |v|_a| ≤ 1 for every letter a; the critical exponent E(w)
  of an infinite word is the supremum of the exponents of its nonempty
  factors; the Sturmian word c_α is the limit of the standard words
  s_0 = 0, s_1 = 0^{d_1−1} 1, s_n = s_{n−1}^{d_n} s_{n−2} for n ≥ 2
  (frames 21–22, file pages 59–61). Rampersad et al. (2018) built infinite
  balanced words x_k over k letters for 3 ≤ k ≤ 10 from c_α and
  conjectured E(x_k) = (k − 2)/(k − 3) for k ≥ 5; frame 23 (file page 63)
  tabulates the base of each x_k (√2 − 1 for k = 3 and 5; 1/φ² for k = 4;
  (78 − 2√6)/101, (63 − √10)/107, (23 + √2)/31, (23 − √2)/31 and
  (109 + √13)/138 for k = 6 to 10, with their continued fractions) and
  states that the deck resolves the conjecture for k ≤ 8. The method
  asserts, by two first-order predicates over a DFAO for x_k, that a factor
  of exponent (k − 2)/(k − 3) exists and that none of larger exponent does;
  both evaluate to true for 5 ≤ k ≤ 8 (frame 26, file page 70, Table 1:
  24, 210, 591 and 781 states in a column headed only States, the frame not
  naming the automaton it counts, the k = 8 run taking 360 GB and two
  hours; the k = 9 and k = 10 rows, of 780 and 1458 states, have no
  recorded run). Frame 24 (file page 65) observes that the DFAO are small
  in least-significant-digit-first notation, and frame 27 names a factor
  attaining the exponent for k = 6, 7 and 8.
- *Critical exponent of rich words* (frames 28–42, file pages 74–108). A
  finite word is rich when it has as many distinct nonempty palindromic
  factors as its length, and an infinite word when all its factors are;
  Pelantová and Starosta (2013) proved that no infinite rich word is
  square-free, so the repetition threshold of rich words exceeds 2, and Vesti
  (2017) posed the problem of determining it. With φ: 0 ↦ 01, 1 ↦ 02, 2 ↦ 022
  and τ: 0 ↦ 0, 1 ↦ 01, 2 ↦ 011, the Theorem on frame 30 (file page 81)
  asserts that r = τ(φ^ω(0)) = 00100110010··· is rich with E(r) = 2 + √2/2,
  and a remark credits Currie et al. with proving that r attains the
  repetition threshold. The word is handled in the Pell system, built by
  `ost pell [0] [2];`, after the observation that the lengths |τ(φ^i(0))|
  satisfy L_0 = 1, L_1 = 3 and L_i = 2 L_{i−1} + L_{i−2} for i ≥ 2, at which
  point the deck says only that r "might be Pell-automatic" (frame 31, file
  page 84); frame 32 states that a DFAO found by Angluin's L* algorithm
  produces r, with an induction proof not shown. Richness is checked through
  the predicates FactorEq, Palindrome, Occurs and RichFactor and the Glen et
  al. characterization (a finite word is rich exactly when every prefix has a
  unioccurrent palindromic suffix), and the irrational critical exponent is
  reached as the increasing limit of the exponents 2 + (P_{m+1} −
  1)/(P_{m+1} + P_m) of the maximal high-power repetitions read off the
  automaton for HighestPowers, in quantities P_m the frames do not define
  (frames 33–42).
- *Antisquare avoidance* (frames 43–46, file pages 111–118). An antisquare is
  a binary word x x' with x' the complement of x. With ϕ: 0 ↦ 001, 1 ↦ 01 and
  τ: 0 ↦ 0001, 1 ↦ 01, the deck claims, under the label Claim rather than
  Theorem, that the only antisquares in w = τ(ϕ^ω(0)) are 01 and 10 and its
  critical exponent is small (frame 44, file page 113); a DFAO over the
  Fibonacci system produces w (frame 45), the predicate AntisqLengths accepts
  only p = 1 (its printed form leaves the position variable i unquantified),
  and E(w) = 2 + φ, φ the deck's symbol for the golden ratio, is reported as
  computed in Walnut, with the further claim that 2 + φ is the repetition
  threshold of the infinite binary words having no antisquare longer than 2
  (frame 46, file page 118).

**Consumers.** No page consumes a statement of the deck. Three pages name
it, each as a catalog reference, and each agrees with the print:
[[library/dynamics_symbolic|the symbolic-dynamics shelf]] lists it as the
author's 47-frame deck on the project of the paper and the thesis, with its
read status; the paper's card
names it as the slide deck of the same title; the thesis's card names it
as the author's talk on the same project. The title frame (file page 1)
prints the title, author, supervisor, school and university as the Source
section records them, and the last frame is numbered 47/47.

**Hooks.**
[[library/baranwal_schaeffer_shallit_2021_ostrowski_automatic/_index|The Baranwal–Schaeffer–Shallit (2021) card]]
is the paper's card, which names the thesis as its open surrogate, and
[[library/baranwal_2020_ostrowski_decision_algorithms_thesis/_index|Baranwal (2020, thesis)]]
is the thesis's card; this deck is a talk on the same project. Its hooks
are the Ostrowski bundle's,
prospective: the same L229 and L68 doors that the held
[[library/hieronymi_terry_2014_ostrowski_addition_automata/_index|Hieronymi–Terry (2015)]]
and [[library/hieronymi_2021_decidability_sturmian_words/_index|Hieronymi et al. (2024)]]
cards link, with no page consuming any member of the bundle. What the deck
adds to the bundle is the compact form of the general adder, nine states
(r, s) with r, s ∈ {−1, 0, 1} reading the partial quotient d_i beside each
digit difference, and the reason Walnut's three-input adders cover
quadratic α only; a door that wanted the adder would cite the thesis or
the paper for it.

**Read status: claims checked** for the statements read clause by clause on
the page images: the title (title frame, file page 1) and the aim (frame 2);
the definitions of numeration system, convergents, canonical Ostrowski
representation and automatic sequence (frames 3, 5, 6 and 7); Theorem 1
(frame 8); the adder's acceptance condition, Figure 3, the Main Theorem, the
case split of the proof sketch and the transition function (frames 11, 12,
13, 15, 16, 17 and 18); the quadratic-irrational scope of the implementation
(frame 19); the definitions of balanced word, critical exponent and Sturmian
standard words, the table of bases with the Rampersad et al. conjecture and
its resolution for k ≤ 8, the least-significant-digit observation and Table 1
(frames 21, 22, 23, 24 and 26); the rich-word background, the rich-word
Theorem, the Pell recurrence and the value E(r) (frames 29, 30, 31 and 42);
the antisquare definition, the Claim and the value E(w) (frames 43, 44 and
46); and the further directions (frame 47). The remaining frames, among them
the base-k example (frames 9–10), the proof frame 14, the Walnut commands and
automata figures, the factors of frame 27, the rich-word definitions and
predicates of frames 28 and 33–41 and the DFAO of frame 45, were read in the
text layer only and are **unread** in the anatomy's sense. No proof was
verified, the deck's proofs being sketches, and no statement was compared
with the thesis or the paper. No page consumes any statement of the deck.
