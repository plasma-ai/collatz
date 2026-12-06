---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words
desc: |
  Lead from unfiled notes on PF-H2-minus, worked on the two-block statement
  L1206. By the closing text of working notes of October 2026, nothing in
  them proves PF-H2-minus, L528 or L1206; they exclude classes of aperiodic
  block choices for L1206, among them every choice with one letter on a
  quadratic progression. No second reader has read any of it; the arguments
  are kept in working notes outside the corpus.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-12-05T08:50:00Z
updated: 2026-12-06T04:25:41Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

***

**Lead. Nothing on this page is a claim or a report of the corpus.** It records
what working notes of October 2026 on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus, the post-FLOOR residual of L528]],
prove, by their closing text. The notes end with a closing text, which
re-derives the results of the notes' proposals and settles the disputes over
them; "by the closing text" below means as that text states a result. The
corpus has derived none of it and holds none of the arguments.

## What the notes prove, by their closing text

`T` is the shortcut map, on the integers and on the 2-adic integers.
`B_a = (110)^a 10`, and `F*` is the set of infinite concatenations of `B_5`
and `B_6`. `K(F*)` says that no positive integer has a parity word that is
eventually in `F*`; it is
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206, which is open]].
A **choice sequence** is `c = (a_0, a_1, ...)` with every `a_i` in `{5, 6}`.
Put `P_i = sum_(k<=i) (2 a_k + 1)`, `Q_0 = 0`, `Q_i = sum_(1<=k<=i) (3 a_k + 2)`
and `U(c) = -3 sum_(i>=0) 2^(Q_i) 3^(-P_i)`, a 2-adic integer; and
`g(a) = (2a + 1) log2 3 - (3a + 2)`, `G_j = sum_(i<j) g(a_i)`.

1. **Nothing in the notes proves PF-H2-minus, L528 or `K(F*)`: the closing
   text calls all three open.** It proves exclusions for classes of choice
   sequences, and limits of five mechanisms.
2. **Normal form** (1.1, 1.2, 1.4, 4.4 (b)). An integer `x` of either sign has
   the parity word `B_(a_0) B_(a_1) ...` exactly when `(x + 5)/2^(3 a_0 + 1)`
   is `U(c)`. So `K(F*)` holds exactly when no `U(c)` is a positive odd
   integer, and its analog for the map `3x - 1` exactly when none is a
   negative odd integer. For eventually periodic `c`, `-U(c)` is a rational in
   `[3/545747, 3/46075]`. A positive integer with a word of `F*` diverges and
   has `H2_1`, `NT` and `(F)`: PF-H2-minus implies `K(F*)`.
3. **Theorem Q** (3.1; the closing text's own). Suppose that for one letter
   `a*` the set of `i >= 1` with `a_i = a*` agrees, outside a finite set, with
   `{A j(j-1)/2 + B j + C_0 : j >= j_0}` for integers `A >= 1`, `B`, `C_0`,
   `j_0`. Then `U(c)` is irrational, so no integer of either sign has a parity
   word that ends with the word of a tail of `c`. The sequence with a six
   exactly at the perfect squares is of this kind. The proof rests on
   **Lemma P**: for `q = 2^alpha/3^b` and `u = 2^e/3^f` with integers
   `alpha, b >= 1`, `e, f >= 0`, `2^alpha < 3^b` and `3 alpha/2 > b log2 3`,
   the 2-adic number `sum_(k>=0) q^(k(k-1)/2) u^k` is irrational.
4. **Theorem DR-0** (3.2). Suppose there are a real `B` and infinitely many
   disjoint stretches of `c`, in order, the `i`-th starting at `j_i` and made
   of `k_i + 1 >= 2` fives, then exactly `k'_i + 1` sixes, then a five, with
   `G_(j_i) - 17 k_i <= B`, such that for every `r >= 1` the number
   `min_(0<=s<=r) k'_(i+s) - log2(11 k_(i+r))/20` tends to infinity with `i`.
   Then neither `U(c)` nor `U` of a tail of `c` is an integer.
5. **Computed** (Part 6). No `U(c)` is an integer `u` with `0 < |u| <= 2^500`.

**The rest.** The closing text has nineteen numbered sections in four parts:
five on the normal form, four on exact laws for runs of one letter, five on
exclusions and five on what a mechanism cannot do. The other exclusions are a
form of DR-0 on a published bound for 2-adic linear forms in two logarithms,
taken through L591, whose proof the notes did not read (3.3), and one for
sequences with long repetitions (3.4). The mechanisms are truncations of the
series, periodic approximants, 2-adic linear forms in logarithms, the real
completion and payments for each forced defect. Then come nineteen settled
disputes, eight groups of computations and a map of routes.

## Standing, and where the arguments are

No second reader has read any of it; the closing text's own header says that
nobody reviewed it. The closing text was written within the work that produced
the proofs, and Theorem Q with its proof of Lemma P is the closing text's own:
no reader within that work read it. A statement above must be derived on a
claim card, or read by a second reader, before anything is built on it. The
closing text records:

- **Open:** `K(F*)` for every choice sequence of positive entropy, which no
  mechanism in the notes reaches; the sequence with a six exactly at the
  cubes; and whether a rational `U(c)` forces `c` to be eventually periodic.
- **Refuted statements of the proposals,** among nineteen disputes, of which
  it settles sixteen for the readers who tried to refute the proposals within
  that work: the exclusion for long repetitions without "not eventually
  periodic", false on the constant sequence of fives; and the converse of a
  run law without its sign condition.
- **Not checked:** published theorems are used as library cards record them,
  proofs unread; some computed figures are quoted and were not run again.

The arguments are not in the corpus: they are kept in working notes outside
the corpus. The notes consist of the closing text, with the nineteen numbered
sections of results and their proofs; the statement of the problem; the five
proposals with the reports of their readers; and the eight programs that the
closing text cites, with their outputs.

## How it meets what the corpus has

- **Statement 2.**
  [[research/models_computation/guarded_mod8_termination/integer_subcase|The page on the integer subcase of L1206 has the block map, the 2-adic series and the exclusion of eventually periodic codings for positive integers]];
  the closing text adds the negative integers.
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The page on blocks at the pole -5 has its last sentence in the form that L528 excludes a positive integer with infinitely many blocks `(110)^r 10`, `r >= 3`]].
- **Statements 3 and 4.** The corpus has no exclusion of an aperiodic choice
  sequence: the card of L1206 says that the aperiodic codes are open, and
  [[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/_index|a reduction through Padé windows of the block word is on file with its lemma refuted]].
- **Lemma P.** The corpus has it at other parameters only:
  [[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774 (tier 0) proves the same irrationality for `q = (2^9/3^6)^m` and `u = (2/3) (2^9/3^6)^p`]],
  and
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|the lead on steady drift has it, as its Lemma TQ, for `q` and `u` powers of `128/243`]].
  Theorem Q needs `q = 2^(17A)/3^(11A)` or `2^(20A)/3^(13A)`.
- **Statement 5 and the limits of the mechanisms.** Nothing was found. The
  search, on 2026-12-05, was of the ledger, the research and theory pages and
  the library for the fixed strings `K(F*)`, `(110)^5`, `545747`, `46075`,
  `quadratic progression`, `double run` and `double-run`. The matching lines
  were read on the pages linked here and in the ledger; the other matching
  pages were not read.
- **No statement of the closing text was found to contradict a page of the
  corpus.**
- **Formalized statements on Padé approximants and Hankel determinants.** A
  scan of an outside Lean library, made on 2026-12-06, found nothing there
  that bears on PF-H2-minus: by one reading of its files on the two
  subjects, which was not checked against the Lean text, its Hankel
  criterion measures an order in `1/z` of a formal Laurent series and not a
  2-adic valuation, and gives no approximant to a series `U(c)`
  ([[../library/paperlib_2026_formalized_papers_lean_library/_index|the library's card says what was read]]).

**What would make it usable.** Theorem Q with Lemma P is short and
self-contained: derived on a card, it would be the first exclusion on file of
aperiodic block choices for L1206, by a mechanism that L774 has at other
parameters. It would give nothing for PF-H2-minus or L528.
