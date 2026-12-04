---
name: inselmann_2024_approximation_collatz_map
title: 'Inselmann (2024): an approximation of the Collatz map and a lower bound for the average total stopping time'
desc: |
  arXiv preprint in three versions: outside a set of n <= N of size at
  most C N^(1-D), the first d log n ordinary Collatz steps of n stay
  within n^(+-eps) of n e^(-j/d), d = 3/log(4/3), for every step j at
  once (Theorem 3.7), with the same for the shortcut and Syracuse maps,
  and a lower bound for the average total stopping time. Statements
  checked against the print. One independent reading of the proof of
  Theorem 3.7 is on record; the proof is not otherwise verified here.
tags: []
sources:
- Manuel Inselmann, An approximation of the Collatz map and a lower bound
  for the average total stopping time, arXiv:2402.03276, version 3,
  August 13, 2024, 32 pages.
license: reserved
created: 2026-12-01T19:15:27Z
updated: 2026-12-04T02:09:50Z
---

# Inselmann (2024): an approximation of the Collatz map and a lower bound for the average total stopping time

[[_index|..]]

[[inselmann_2024_approximation_collatz_map/theorem_3_7|theorem_3_7]]: For every eps > 0, all but C N^(1-D) of the m <= N satisfy
(3/4)^(k/3) m^(1-eps) <= Col^k(m) <= (3/4)^(k/3) m^(1+eps) for every
0 <= k <= 3 log_2 m/(2 - log_2 3) at once; C and D depend on eps and
are not explicit. Theorem 1.9 is the same set with density one only.

***

## Source and access

Manuel Inselmann, *An approximation of the Collatz map and a lower bound
for the average total stopping time*, arXiv:2402.03276. The arXiv record
(https://arxiv.org/abs/2402.03276v3, read on 2026-12-01) lists three
versions, of February 5, 2024, February 8, 2024 and August 13, 2024, and
its comment on version 3 says that the exposition was changed and that an
outline of the proof of the main result and an approximation result for
the Syracuse map were added. The record gives arXiv's non-exclusive
distribution license
(https://arxiv.org/licenses/nonexclusive-distrib/1.0/), the term recorded
here as reserved. The copy read is the PDF of version 3, 32 pages; printed
page numbers are file pages.

No file of this source is held, because no license on record permits
redistribution. The card cites the edition it names above.

## Checks on record

**An independent reading of Theorem 3.7 and its proof, 2026-12-01.** It
was made by the model Claude Fable 5.2 in a fresh session, from the PDF of
version 3, and it had not seen the argument of the corpus that uses the
theorem. It is not a review filed under the corpus's verification rules.

- **The statement.** Theorem 3.7 with Definition 2.6 is as
  [[inselmann_2024_approximation_collatz_map/theorem_3_7|its page here]]
  states it: the ordinary map, every positive integer start, every integer
  step in the range at once, and at most `C N^(1-D)` exceptions up to N,
  with C and D depending on ε and not explicit.
- **Cite Theorem 3.7, not Theorem 1.9.** Theorem 1.9 (page 5) is the same
  set with the conclusion "of natural density 1", which carries no rate.
  The power saving is Theorem 3.7's.
- **The proof.** The reading checked by hand every statement that Theorem
  3.7 depends on: Lemmas 2.1, 2.3, 2.5 and 2.7 to 2.17, Proposition 2.4,
  Theorems 2.18 and 3.3, and the proof of Theorem 3.7 itself. It found no
  gap and no wrong step. It did not check Theorems 3.1, 3.2, 3.4 to 3.6
  and 3.8 or the proof of Theorem 1.7, which Theorem 3.7 does not use.
- **Its repairs are minor.** A few ranges of parameters; the bound
  `m/2^k <= Col^k(m) <= 2 * 2^k m` of display (3.17), which the paper
  calls easy to see and the reading proved by induction; a closing
  sentence of the induction in Theorem 2.18; and misprints. None changes a
  statement used later.
- **What the proof imports.** Hoeffding's inequality, which the reading
  took on trust, and the bijection between residues modulo `2^N` and words
  of N parities (the paper's Proposition 2.4, credited to Terras and
  Everett), which the reading proved again.
- **What the statement gives in numbers:** nothing. D and C are not
  explicit, the proof uses "for sufficiently large m" many times, and by
  the reading's rough count, which it did not verify, D is extremely
  small. In the reading's data, at `ε = 1/20` every `n <= 10^6` is
  exceptional.

**The reading's data.** From one reading; not checked a second time. The
reading's programs are not in the repository and the figures were not
rerun. Call n exceptional for ε when some integer k with
`0 <= k <= 3 log_2 n/(2 - log_2 3)` violates one of the two bounds of
Theorem 3.7.

- Every `n >= 2` with `n^ε < 9/4` is exceptional. At the last three
  integers k of the range the upper bound is below `(4/3) n^ε`, since
  `(3/4)^(k/3) n` is 1 at the end of the range and is below 4/3 within
  three steps of it. Three consecutive values of the ordinary map are not
  all 1 or 2, so one of them is at least 3. At `ε = 1/20` this makes every
  n from 2 to `(9/4)^20`, about `1.1 * 10^7`, exceptional, and the
  constant C of the theorem has to absorb them.
- The reading drew 2000 integers at random in `[2^b, 2^(b+1))` for each b
  below and computed, in floating point, the share that is exceptional.

| b    | ε = 0.05 | ε = 0.10 | ε = 0.20 | ε = 0.30 | ε = 0.50 |
| ---- | -------- | -------- | -------- | -------- | -------- |
| 20   | 1.0000   | 1.0000   | 0.9945   | 0.8815   | 0.4440   |
| 40   | 1.0000   | 1.0000   | 0.9290   | 0.5380   | 0.1205   |
| 80   | 1.0000   | 0.9945   | 0.6315   | 0.2500   | 0.0205   |
| 160  | 1.0000   | 0.9020   | 0.3050   | 0.0635   | 0.0000   |
| 320  | 0.9930   | 0.6500   | 0.0990   | 0.0055   | 0.0000   |
| 640  | 0.9060   | 0.3410   | 0.0105   | 0.0000   | 0.0000   |
| 1280 | 0.6635   | 0.1060   | 0.0000   | 0.0000   | 0.0000   |
| 2560 | 0.3625   | 0.0125   | 0.0000   | 0.0000   | 0.0000   |

The share falls with the size of n. At `ε = 0.10` about a third of the
sampled integers near `2^640` are still exceptional. These are samples
and prove nothing about the theorem's constants.

A later reader should read the induction of Theorem 2.18 (pages 20 to 22)
and Lemma 2.13 a second time.

## Digest and reading status

**Read status: claims checked.** Read on the page images of version 3:
Theorem 1.9 (page 5), Definition 2.6 and Lemma 2.7 (page 8), and Theorem
3.7 with the first page of its proof (page 28). The rest is known here
through the reading named above, and no proof is verified here.

**Results.**

- [[inselmann_2024_approximation_collatz_map/theorem_3_7|Theorem 3.7]]
  (page 28): for every ε > 0 the set of positive integers m with
  `(3/4)^(k/3) m^(1-ε) <= Col^k(m) <= (3/4)^(k/3) m^(1+ε)` for every
  `0 <= k <= 3 log_2 m/(2 - log_2 3)` is ∗-dense: its complement up to N
  has at most `C N^(1-D)` elements, for some `C > 0` and `0 < D <= 1`.

**Maps and conventions.** `Col(m) = m/2` for even m and `3m + 1` for odd
m; `T(m) = m/2` for even m and `(3m + 1)/2` for odd m, the corpus's
shortcut map; both on the positive integers (page 1). The parity sequence
of m is `p(m)_k`, 0 if `T^k(m)` is even and 1 if it is odd. For odd m,
`Syr(m) = (3m + 1)/2^(ν_2(3m+1))` (page 5). A set S of positive integers
has (C, D)-density if the share of `[1, N]` that it holds is at least
`1 - C/N^D` for every positive integer N, and it is ∗-dense if it has
(C, D)-density for some `C > 0` and `0 < D <= 1` (Definition 2.6, page 8).
Finite intersections and supersets of ∗-dense sets are ∗-dense, and so
are the sets that omit finitely many integers (Lemma 2.7, page 8).

**Other statements, as the introduction prints them (page 5).** Theorem
1.6: the partial sums of the parity sequence stay within `ε log_2 m` of
`k/2` for every `k <= log_2 m/(1 - log_2 √3)`, on a set of natural
density 1. Theorem 1.7: the lower limit of the average of the total
stopping time over `m <= x`, divided by `log_2 x`, is at least
`1/(1 - log_2 √3)`. Theorem 1.8: if the total stopping time is at most
`C log_2 m` for every m, that average has the limit `1/(1 - log_2 √3)`.
Theorem 1.10: the analogue of Theorem 1.9 for the Syracuse map on odd m,
with the factor `(3/4)^k` and the range `k <= log_2 m/log_2(4/3)`.

**Limits.** The statements concern sets of starts of density one, with a
power saving in Theorem 3.7, and say nothing about any single orbit. The
range of Theorem 3.7 ends where the typical orbit has come down to size
`m^(±ε)`; nothing is stated beyond it. The constants are not computed.

**Bearing on the corpus.** No claim is conditional on the paper.
Theorem 3.7, in the form on its result page, gives at once that a
start with a value that stays at or above itself for a short time,
taken before the time `d log n`, is rare with a power saving.
[[../wiki/theory/g2_divergence/L13524_finite_horizon_criterion/_index|Clause (c) of L13524]]
proves that in the corpus, from the descent of a typical path, and
[[../wiki/theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525]]
records the route through Theorem 3.7 as a remark.
