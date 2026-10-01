---
name: library/maynard_2016_primes_restricted_digits/lemma_10_1
desc: |
  Maynard's Lemma 10.1: the decimal normalized Fourier bound, its exact
  modulus hypotheses, and the immediate definitions in the held v2.
tags: []
sources: []
created: 2026-09-11T03:43:34Z
updated: 2026-09-11T07:10:24Z
---

# library/maynard_2016_primes_restricted_digits/lemma_10_1

***

James Maynard, *Primes with restricted digits*, arXiv:1604.01041v2 [math.NT],
dated 28 October 2019 in the held PDF. The statement is on printed page 33,
PDF index 32 (zero-based), file page 33. The
[[library/maynard_2016_primes_restricted_digits/_index|source card records the held version and its reading limits]];
the [held PDF](maynard_2016_primes_restricted_digits.pdf) is the primary text.

Read status: **claims checked**, limited to the complete printed Lemma 10.1
statement and immediate definitions below. The earlier record describes an
author's clause-by-clause page-image comparison and reports the source proof
unread. That historical author activity is not independently certified. The
separate source-statement review retained below does not verify a proof or
Collatz application.

## Definitions and conventions

On printed page 1, the source fixes $a_0\in\{0,\ldots,9\}$ and defines

$$
\mathcal A_1
=\left\{\sum_{0\le i\le k}n_i10^i:
n_i\in\{0,\ldots,9\}\setminus\{a_0\},\ k\ge0\right\}.
$$

It describes this as the set of numbers with no digit equal to $a_0$ in
their decimal expansion. The displayed definition preserves the source's
indexing and digit convention.

Section 3, printed page 6, specifies that sums such as $\sum_{n<X}$ run over
integers $0\le n<X$. The notation $1_{\mathcal A_1}$ denotes the indicator
of $\mathcal A_1$, and $e(x)=e^{2\pi i x}$. Equation (3.1), recalled on
page 33, defines

$$
F_Y(\theta)
=Y^{-\log 9/\log 10}
\left|\sum_{n<Y}1_{\mathcal A_1}(n)e(n\theta)\right|.
$$

Thus the absolute value encloses the exponential sum. Page 6 requires $Y$
to be a positive integral power of ten whenever $F_Y$ occurs; page 33
repeats the integral-power-of-ten convention. The parenthetical convention
for section 16 on page 6 is outside this decimal statement and is not used
here. The paper's separate global convention on page 6 makes $X$ a suitably
large integral power of ten; it does not replace the scale $Y$ in (3.1).

Pages 5–6 give the asymptotic notation conventions. A subscript records
dependence of an implied constant on a parameter; implied constants may
depend on the paper's single fixed sufficiently small positive $\epsilon$.
The statement below retains the source's $\ll$ notation and its expressly
absolute constant $c>0$; it supplies no numerical value for either constant.

For interpreting the statement, $(u,v)=1$ means that $u,v$ are coprime.
The modulus factorization is read in positive integers, and $\theta,\eta$
are real frequency variables. These domain words make the usual modulus
and frequency interpretation explicit; the printed lemma itself expressly
calls $a$ an integer and leaves the other domains implicit. Page 6 notes
that several variables are implicitly non-negative integers.

## Statement

**Lemma 10.1 ($\ell^\infty$ bound, Lemma 8.2 restated).** Let

$$
q<Y^{1/3}
$$

be of the form $q=q_1q_2$ with $(q_1,10)=1$ and $q_1>1$, and let

$$
|\eta|<Y^{-2/3}/2.
$$

Then for any integer $a$ coprime with $q$ we have

$$
F_Y\!\left(\frac aq+\eta\right)
\ll \exp\!\left(-c\frac{\log Y}{\log q}\right)
$$

for some absolute constant $c>0$.

The two restrictions on $q_1$ are printed explicitly. The statement adds
no separate size range, prime-support condition, divisibility requirement,
or coprimality condition on $q_2$ beyond its role in $q=q_1q_2$.
In particular, a condition such as $(q_1,q_2)=1$ or a requirement that
$q_2$ divide a power of ten is not part of this printed statement.
Both inequalities involving $q$ and $|\eta|$ are strict. The quantified
$a$ is any integer coprime with $q$, not just a specified representative
between zero and $q-1$.

## Author-recorded coverage

The author reports inspecting the following statement/definition regions in
page images. The locations refer to the held v2. The earlier 70-page total
remains unverified by the selected independent examination.

| Printed page | PDF index (zero-based) | File page | Inspected region |
| --- | --- | --- | --- |
| 1 | 0 | 1 | Definition of $a_0$ and $\mathcal A_1$; title, author and version margin separately. |
| 5 | 4 | 5 | Opening of section 3, Notation: asymptotic notation and dependence of constants. |
| 6 | 5 | 6 | Notation through $e(x)$, including integer sums, (3.1), $Y$, and the indicator. |
| 33 | 32 | 33 | Recalled normalization through the complete Lemma 10.1 statement. |

The author reports reading the intervening page-33 displays (10.1)–(10.3)
and their surrounding product and periodicity discussion within that region.
They are not separately extracted or verified here. The author reported that
no additional definition was required to read the statement in its source
notation; this is not an independent formal-domain closure.

The source calls Lemma 10.1 a restatement of Lemma 8.2. The author reports
not following that reference. The proof begins immediately below the statement
on printed page 33; the author reports inspecting only its location label,
not its contents. That extraction records no source-proof, Lemma 10.2–10.4
statement, main-prime-theorem, other-edition or erratum inspection. These are
historical author coverage reports, not whole-source coverage.

## Independent source-statement review

The [[library/maynard_2016_primes_restricted_digits/evidence/verify/lemma_10_1/_index|retained independent review reports a scoped source-statement PASS]]
for literal Lemma 10.1, its necessary explicit definitions and conventions,
supported source locators, and only the selected consumer citation and reading
notice. The reviewer rendered, displayed and read full PDF pages 1, 5, 6 and 33
as context, including the opening proof paragraph and Taylor inequality chain
on page 33. That proof text was not verified, algebraically compared or used
to supply a missing assessed premise. The record keeps implicit-domain
interpretations distinct from explicit source hypotheses. It verifies no source
proof, main prime theorem, other result, consumer application, exclusion,
decimal-to-other-base or fiber transfer, formal domain closure, or tier.

The report distinguishes observed edition/date/page labels from unverified
70-page extent, publication, provenance, redistribution and original-filename
or byte-preservation history. Other results and contextual reading remain
unassessed. Historical author proof-unread language does not describe the
reviewer's later full-page context reading.

## Corpus relevance

The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|digit-fiber-count lead cites Lemma 10.1 for a hypothesis-based exclusion]]
at base-power moduli. Its two named conditions, $q_1>1$ and
$(q_1,10)=1$, occur in the printed statement. This page makes the full
statement and normalization available for that citation. It does not assess
the exclusion verdict, verify an application, or import an estimate into
the consumer. Any decimal-to-other-base or fiber transfer remains outside
this extraction.
