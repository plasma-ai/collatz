---
name: crmaric_2025_irrationality_certain_super_polynomially_decaying_series
title: "Crmarić–Kovač (2025): On the irrationality of certain super-polynomially decaying series"
desc: |
  The series of 1/((n+1)(n+2)...(n+f(n))) takes every positive real value,
  rationals included, as f ranges over positive-integer sequences tending to
  infinity; with f nondecreasing the values form a null set. A counterexample
  pattern for the corpus's seed-irrationality line (L601's TIF*), with a
  Kakeya-type lemma for series whose terms are chosen from finite sets.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-16T00:44:01Z
---

# Crmarić–Kovač (2025): On the irrationality of certain super-polynomially decaying series

[[_index|..]]

[[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/lemma_4|lemma_4]]: Generalizes Kakeya's subsum lemma to series whose n-th term is chosen from a
finite set: if the remaining spread dominates the largest gap the sums fill
finitely many intervals, and if it stays below the smallest gap they form a
closed set with empty interior.

[[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/theorem_1|theorem_1]]: As f ranges over positive-integer sequences tending to infinity, the sum
over n of one over (n+1)(n+2)...(n+f(n)) takes every value in the open
half-line from zero, so a rational value occurs.

[[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/theorem_2|theorem_2]]: When f is also required to be increasing (nondecreasing in the paper's
proof), the set of sums of the reciprocal-product series has Lebesgue
measure zero and hence empty interior; it does not decide whether a value
in that set is rational.

***

Tonći Crmarić, Vjekoslav Kovač, On the irrationality of certain
super-polynomially decaying series. Colloquium Mathematicum (2025).
arXiv:2504.18712, doi:10.4064/cm9628-5-2025.

The copy read for this card is the arXiv v1 PDF (25 April 2025, 11 pages);
page numbers and labels below are that PDF's, and the journal version's may
differ. The authors give a negative answer to the question of Erdos and Graham
asking whether the sum of 1/((n+1)(n+2)...(n+f(n))) is always irrational when
f(n) is a sequence of positive integers tending to infinity, by generalizing a
classical observation of Kakeya on the set of subsums of a convergent positive
series. They also explain why the variant with f increasing is likely much
harder.

Theorem 1 (p. 2) gives the negative answer: the series takes every value in
$(0,\infty)$ as $f$ ranges over positive-integer-valued functions with
$f(n)\to\infty$. Theorem 2 (p. 3) shows that when $f$ is also required to be
increasing (in the paper's usage nondecreasing: the proof on p. 10 writes
$f(1)\le f(2)\le\cdots$) the set of values has Lebesgue measure zero and empty
interior, so the authors no longer expect an easy negative answer in that case
(p. 3). The tool behind Theorem 1 is Lemma 4 (p. 4), which extends Kakeya's
subsum lemma (Lemma 3, p. 3) from choosing each term or not to choosing it from
a finite set.

**Results.**

- [[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/theorem_1|Theorem 1]]
  (p. 2): the series takes every value in $(0,\infty)$.
- [[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/theorem_2|Theorem 2]]
  (p. 3): with $f$ increasing, the set of values is Lebesgue-null.
- [[crmaric_2025_irrationality_certain_super_polynomially_decaying_series/lemma_4|Lemma 4]]
  (p. 4): sums with one term chosen from each finite set fill finitely many
  intervals when the tail spread eventually dominates the largest gap, and
  form a closed set with empty interior when it eventually stays below the
  smallest gap.

**Read status.** Claims checked: the statements of Theorems 1 and 2 and
Lemma 4 were read clause by clause on the arXiv v1 PDF; the proofs were read
for structure only.

Source: <https://arxiv.org/abs/2504.18712v1>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2504.18712), every other right
reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A counterexample pattern and a possible technique, not a
consumed result.
[[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]] makes L527
equivalent to TIF*: for every parity word $w$ with DIV* and H1, the 2-adic seed
$\nu(w)$ has infinitely many nonzero binary digits. The leads
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|Tschakaloff ramp seed irrationality]]
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sparse_twist_minimal_fold/_index|sparse-twist minimal fold]]
seek more, irrationality of the seeds of ramp words and of their sparse twists,
through the values of q-series. Theorem 1 is the warning for that line: a
rapidly decaying series whose terms may be chosen freely, subject only to
$f(n)\to\infty$, takes every positive real value, rationals included, so fast
decay alone gives no irrationality, and a proof must use the constraint that
defines the class, as the ramp lead's collapse of the seed to a single
Tschakaloff value does. Lemma 4 applies to any real series whose $n$-th term is
chosen from a finite set of nonnegative numbers with summable maxima, real
evaluations of parity-choice series among them: the value set is a finite union
of intervals or a closed set with empty interior according to how the tail
spread compares with the gaps. The corpus's seeds are 2-adic, and the paper has
no 2-adic statement; no claim or lead cites it.
