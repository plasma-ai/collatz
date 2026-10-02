---
name: library/baranwal_2020_ostrowski_decision_algorithms_thesis
title: "Baranwal (2020): Decision Algorithms for Ostrowski-Automatic Sequences (thesis)"
desc: |
  Aseem Raj Baranwal, *Decision Algorithms for Ostrowski-Automatic
  Sequences*, MMath thesis, University of Waterloo, 2020: a
  canonical-representation recognizer (Theorem 2.1) and an adder reading
  the continued fraction in parallel (Theorem 2.2), a Walnut
  implementation for quadratic irrationals, and applications to
  repetition thresholds, rich words, antisquares and Lucas words; the
  thesis behind the held slide deck and the 2021 paper. UWSpace PDF held;
  Theorem 1.3 and Chapter 2 claims checked.
tags: []
sources: []
license: reserved
created: 2026-09-22T07:21:13Z
updated: 2026-09-22T07:21:13Z
---

# Baranwal (2020): Decision Algorithms for Ostrowski-Automatic Sequences (thesis)

[[library/_index|..]]

[[library/baranwal_2020_ostrowski_decision_algorithms_thesis/baranwal_2020_ostrowski_decision_algorithms_thesis.pdf|baranwal_2020_ostrowski_decision_algorithms_thesis.pdf]]: ...

***

## Source and access

Aseem Raj Baranwal, *Decision Algorithms for Ostrowski-Automatic
Sequences*, Master of Mathematics thesis in Computer Science, University of
Waterloo, Waterloo, Ontario, Canada, 2020, as its title page states; the
acknowledgements name Jeffrey Shallit as supervisor and Jason Bell and Eric
Blais as readers. The thesis is deposited in UWSpace, the University of
Waterloo's repository, as item `9b25240e-3e35-4074-8bcf-08a9d7e7c048`,
handle [10012/15845](https://hdl.handle.net/10012/15845), date issued 13
May 2020. The held file is the repository's PDF, fetched 2026-09-22 from
`https://uwspace.uwaterloo.ca/bitstreams/309ba7a9-9627-417e-99f5-413eb30a0fa9/download`:
65 letter-size PDF pages with a text layer, pdfTeX dated 13 May 2020.
Pages i–ix carry the title page, the author's declaration, the abstract,
the acknowledgements, the dedication, the table of contents and the lists
of figures and tables; pages 1–56 carry the five chapters (1 Introduction,
page 1; 2 Theoretical Framework, 9; 3 Implementation Details, 17; 4
Applications, 22; 5 Open Problems, 45) and the references [1]–[59]
(52–56). The title page prints "© Aseem Raj Baranwal 2020"; no license
notice is printed. Held as
[baranwal_2020_ostrowski_decision_algorithms_thesis.pdf](baranwal_2020_ostrowski_decision_algorithms_thesis.pdf):
1,369,987 bytes, SHA-256
`89501166a92f5b9f7de86d582dbb85cf34231e4df93404f36613cd18120c8b83`.

## Digest and reading status

The thesis has five chapters on printed pages 1–56, which are file pages
10–65 (printed page p is file page p + 9; the front matter i–ix is file
pages 1–9). Chapter 1 (pages 1–8) sets up numeration systems, continued
fractions, automatic sequences and the decidability theorem the work
applies; Chapter 2 (pages 9–16) defines the Ostrowski-α numeration system
and builds the two automata of the framework; Chapter 3 (pages 17–21)
implements the adder in Walnut for quadratic irrationals; Chapter 4 (pages
22–44) applies the procedure to four problems in combinatorics on words;
Chapter 5 (pages 45–51) lists open problems. The statements the consumers
and this card's description name are Theorems 2.1 and 2.2, the first-order
decision procedure (Theorem 1.3) and the Walnut implementation (Section
3.2); with Definition 2.1, which they all presuppose, they were read as
recorded below. This card extracts no result page.

**The numeration system (Definition 2.1, pages 9–10).** For an irrational
α = [d_0; d_1, d_2, …] with convergent denominators q_0 = 1, q_1 = d_1 and
q_i = d_i q_{i−1} + q_{i−2} (recurrence (1.2), page 4), the Ostrowski-α
system writes every integer N ≥ 0 as N = Σ_{0≤i<n} a_i q_i, most
significant digit first, under three digit rules: 0 ≤ a_0 < d_1;
0 ≤ a_i ≤ d_{i+1} for i ≥ 1; and, for i ≥ 1, a digit a_i = d_{i+1} forces
a_{i−1} = 0. The definition asserts that this canonical representation is
unique; the thesis neither proves that nor cites a proof for it
(Ostrowski's 1922 paper, its [40], is cited for the system's name and is
carded at [[library/ostrowski_1922_hamburg/_index|Ostrowski (1922)]]). The
thesis then takes d_0 = 0, since d_0 plays no part in the representation,
so 0 < α < 1, and says that one may further assume d_1 ≥ 2, since d_1 = 1
gives q_0 = q_1 and a last digit that is always 0, so 0 < α < 1/2. The
first convention holds throughout; the second is not kept, since the
balanced-word systems of Section 4.1 for k = 6 to 10 have d_1 = 1 (Table
4.1, page 24; the `ost` calls that build them are on page 26). Example 2.1
(page 10) recovers the Zeckendorf system from α = 1/φ² = [0; 2, 1̄], with
q = 1, 2, 3, 5, 8, …, and Example 2.2 the Pell-based system from
√2 − 1 = [0; 2̄], with q = 1, 2, 5, 12, …. Each digit is compared with the
partial quotient one index up (a_i against d_{i+1}), and the thesis writes
the value of a digit word u as [u]_α.

**Recognizing canonical representations (Theorem 2.1, page 11).** The
first automaton (Figure 2.1) has two states, s_0 accepting and s_1 not. It
reads two words in parallel, most significant digit first: the candidate
x = x_{k−1} ⋯ x_0 and the partial quotients d = d_k ⋯ d_1, so that each
symbol is a pair (d_i, x_{i−1}). From s_0 a pair with x_{i−1} < d_i loops
and the pair (d_i, d_i) moves to s_1; from s_1 only (d_i, 0) returns to
s_0. Theorem 2.1 states, for α = [0; d_1, d_2, …], that this automaton
accepts (x, d) exactly when x is canonical in the Ostrowski-α system. Its
proof is one paragraph matching the transitions to the digit rules; the
rule a_0 < d_1 holds because a final pair (d_1, d_1) ends in s_1. The
partial quotients are an input read beside x, not constants built into the
automaton. The thesis does not discuss the finiteness of the pair alphabet
when the partial quotients are unbounded; Section 5.2 (page 48) names
unbounded partial quotients as the obstacle to a general implementation.

**The adder (Sections 2.3.2–2.3.4, pages 12–16).** The second automaton
reads three canonical representations x, y, z, padded with leading zeros
to a common length k, together with d, and is built to accept exactly when
[x]_α + [y]_α = [z]_α. Following an idea the thesis credits to Luke
Schaeffer, it works on the digit differences w_i = z_i − (x_i + y_i) and
reads the pairs (d_i, w_{i−1}). Its states are the nine pairs (r, s) with
r, s ∈ {−1, 0, 1}; the initial state is (0, 0) and the final states are
those with s = 0. The construction is arranged so that, from state (r, s)
with i symbols left to read, acceptance means
Σ_{0≤j<i} q_j w_j = r q_{i−1} + s q_i (display (2.1), page 12), which at
(0, 0) with the whole input left is the addition relation itself. Theorem
2.2 (page 13) is the transition law: from any state (r, s), a symbol
w_{i−1} can lie on an accepting path only if w_{i−1} = r + s d_i − t for
some t ∈ {−1, 0, 1}, and it then leads to the state (s, t). The proof
(pages 13–15) bounds the value of the unread suffix between −2q_{i−1} + 2
and q_{i−1} − 1, derives r + s d_i − 1 ≤ w_{i−1} ≤ r + s d_i + 1 (display
(2.2)) and records the transition function
δ((r, s), r + s d_i − t) = (s, t) (display (2.3)); this is a digest of the
argument, not a check of it. The nine-state automaton, three transitions
per state, is Figure 2.2 (page 13). Section 2.3.4 (pages 15–16) removes
the transitions labelled d_i + 1 and d_i + 2 (a difference w_{i−1} never
exceeds d_i), the transition −1 out of (0, 0), and then the states (1, 1)
and (0, 1), which no accepting path can use; the seven-state result is
Figure 2.3 (page 16), the automaton Chapter 3 implements. Two facts about
the print bear on the consumers' attribution of the addition automaton to
Theorems 2.1 and 2.2: Theorem 2.1 concerns the recognizer of canonical
representations, not the adder; and Theorem 2.2 states the form and target
of the usable transitions, while the claim that the automaton accepts
exactly the addition relation is carried by the construction around (2.1)
and the remark on page 13 that r_0 = s_0 = 0, with no separately numbered
theorem, and can be checked mechanically for a generated instance by the
predicates of Section 3.3, which page 21 runs for the Fibonacci system. The
thesis's own introduction (page 1) calls Theorems 2.1 and 2.2 "the main
result about recognizing Ostrowski addition", and the consumers follow
that framing.

**Decidability (Theorem 1.3, page 6; page 7).** Theorem 1.3 is presented
as known, with Shallit's 2013 survey (its [53]) as the source and Büchi's
extension of Presburger arithmetic by the function V_k behind it:
there is an algorithm that decides any proposition built from addition,
subtraction, comparisons, logical connectives, both quantifiers and
indexing into any number of automatic sequences. The thesis applies it to
Ostrowski-automatic sequences through the remark on page 7 that the
theorem carries over to any numeration system whose addition an automaton
recognizes, Chapter 2 supplying that automaton; no numbered theorem states
the Ostrowski case. The term Ostrowski-automatic itself receives no
numbered definition: page 7 calls a sequence N-automatic, for a numeration
system N, when a DFAO that reads the representation of n in N outputs the
n-th term at the last state reached, and Theorem 4.2 (page 24, attributed
to Rampersad, Shallit and Vandomme, its [46, Theorem 12]) uses the term
Ostrowski α-automatic in that sense for the words built from a
characteristic Sturmian word by periodic substitution.

**The implementation (Chapter 3, pages 17–21; Section 5.2, pages 48–49).**
Walnut's adders are three-input automata accepting x + y = z, so the
module the thesis adds generates the representation and addition automata
only for a quadratic irrational α, whose continued fraction is eventually
periodic: its command `ost` takes a name, the preperiod [d_1, …, d_m] and
the period [d_{m+1}, …, d_{m+n}] (Example 3.1, page 18, generates the
Fibonacci system from α = 1/φ² with preperiod [0 2] and period [1]). The
print indexes the preperiod two ways and does not remark on it: Section
3.2 and Table 3.1 (page 18) start it at d_1, while page 4's example,
Example 3.1 and every `ost` call printed on page 26 start it at d_0.
Section 3.2 (pages 18–20) builds a nondeterministic automaton whose states
are triples (b, i_s, i_c), with b one of the seven states of Figure 2.3 and
i_s, i_c the starting and current index into the continued fraction, by
breadth-first search from every possible starting index, stepping the
index down with each symbol and continuing from m + n when it reaches
m + 1 so that the period repeats, and marking final the states with s = 0
and index 1; the result is determinized and minimized (Hopcroft). Because
the transitions depend only on the difference w_i, each label becomes the
set of digit triples (x_i, y_i, z_i) with z_i − x_i − y_i equal to it (page
17). Section 3.3 (pages 20–21) gives predicates that verify a generated
adder inside Walnut, after Mousavi, Schaeffer and Shallit (its [37]): every
pair has exactly one sum (displays (3.1) and (3.2)), addition is
associative, x + 0 = x, and an induction step phrased with a first-order
successor predicate. The only run the print reports is the Fibonacci
system's: Table 3.2 in Section 3.4 (page 21) lists its commands and reports
the base case and the induction step true. Page 2 links the code
at `https://github.com/aseemrb/Walnut/`. Section 5.2 states the limit
plainly: an arbitrary irrational may have unbounded partial quotients, so
its continued fraction need not be eventually periodic, and a general
implementation would need all four inputs, partial quotients included,
encoded in one common numeration system such as binary.

**Applications and open problems (Chapters 4 and 5), read in the text
layer for framing only.** Section 4.1 (pages 22–27) takes the conjecture
of Rampersad, Shallit and Vandomme (its [46]) that the smallest critical
exponent an infinite balanced word on k ≥ 5 letters can have is
(k − 2)/(k − 3), builds their words x_k from a characteristic Sturmian word
and two constant-gap words with the slopes of Table 4.1 (page 24: √2 − 1
for k = 3 and 5, 1/φ² for k = 4, further quadratic irrationals for k = 6 to
10), makes them Ostrowski-automatic by Theorems 4.1 (Allouche–Shallit's
Theorem 9.1.15) and 4.2, and settles k = 5 to 8 by computation, reporting
k = 9 and 10 as infeasible on 400 GB of memory (page 24; Table 4.2, page
27). Sections 4.2–4.4 (rich words, antisquares, Lucas words) were not read
beyond their headings and the opening of Section 4.2 (page 27). Chapter 5
proposes order-m numeration systems built from m irrationals (Section 5.3,
page 49) and conjectured lower bounds for the repetition threshold of rich
words (Section 5.4, page 50); Section 5.1 was not read.

**Hooks.** Three authored pages outside this folder name the thesis, none
a claim or research page (the generated library index row aside).
[[library/dynamics_symbolic|The symbolic-dynamics shelf]] catalogs it as
the thesis on Ostrowski-automatic sequences, with the addition automaton
for a generalized Ostrowski system attributed to Theorems 2.1 and 2.2 and
with first-order decision procedures in Walnut, the open surrogate the
2021 paper's card names: the theorem attribution follows the thesis's
introduction and is qualified above (Theorem 2.1 is the
canonical-representation recognizer, Theorem 2.2 the adder's transition
law), the Walnut procedures are Chapter 3's and hold for quadratic α only,
and the shelf line carries this card's read status.
[[library/baranwal_schaeffer_shallit_2021_ostrowski_automatic/_index|The Baranwal–Schaeffer–Shallit (2021) card]]
names this thesis as the open surrogate of the paper, which is not held,
and says it covers the same material: the thesis's own account (page 2) is
that parts of Chapters 2 and 5 and of Sections 4.1–4.2 reproduce, word
for word, text from the author's two 2019 conference papers with Shallit
(its [4] and [5]) and from a paper then to be submitted to Theoretical
Computer Science; how far the published paper's definitions, adder and
decision procedures match the thesis's cannot be checked without the
paper.
[[library/baranwal_2020_ostrowski_decision_algorithms_slides/_index|Baranwal (2020, slides)]]
is the author's talk on the same project and sends a reader to this thesis
or the paper for any statement, recording that the deck's statements have
not been matched to the thesis's numbered theorems; the thesis's own
statements on the adder and the decision procedure are the ones digested
above. The bundle hooks are unchanged and prospective: the same L229 and
L68 doors that the held
[[library/hieronymi_terry_2014_ostrowski_addition_automata/_index|Hieronymi–Terry (2015)]]
and [[library/hieronymi_2021_decidability_sturmian_words/_index|Hieronymi et al. (2024)]]
cards link, with no page consuming any member of the bundle; the thesis
cites Hieronymi and Terry (its [31], page 10) for the recognizability of
addition when α is quadratic, the case its Chapter 3 implements.

**Read status: claims checked.** Theorem 1.3 (page 6); Definition 2.1 with
its two conventions and Examples 2.1 and 2.2 (pages 9–10); Theorem 2.1
with Figure 2.1 (page 11); the adder's input convention, state set and
invariant (2.1) (page 12); and Theorem 2.2 with Figure 2.2 (page 13) were
read clause by clause on the page images and in the text layer of the held
file. The transition law (2.3), the state elimination and Figure 2.3
(pages 15–16) and the implementation's restriction to quadratic α (pages
17–18) were read the same way, as the exposition those statements' use
depends on; the recurrences (1.1)–(1.2) (page 4), Definitions 1.1–1.4 and
the N-automatic notion (pages 2–7), the rest of Chapter 3 (pages 19–21),
Section 4.1 (pages 22–27) and Sections 5.2–5.4 (pages 48–50) were read in
the text layer, with Table 4.1 (page 24) and the `ost` calls of page 26
also on the page images. No proof grade applies: the proofs of Theorems
2.1 and 2.2 were read as exposition and not verified, and the Fibonacci
verification of Table 3.2 was not rerun. Unread: Sections 4.2–4.4 and 5.1,
the proofs of Chapter 4, and the 2021 paper the thesis parallels, which is
not held.
