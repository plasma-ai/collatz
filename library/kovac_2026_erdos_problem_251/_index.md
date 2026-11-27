---
name: kovac_2026_erdos_problem_251
title: "Kovač (2026): On the Erdős problem #251"
desc: |
  Unrefereed two-page note bylined ChatGPT 5.4 Pro, orchestrated by Kovač:
  integers g_n >= 2 with g_n = o(p_n) and the sum of p_n/(g_1...g_n) exactly
  1, carries chosen by congruence making every term telescope. A pattern of
  perpetual exact cancellation, context for the termination demand of L601's
  TIF* and the hop_cancellation_chain lead; not consumed.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-11-25T14:39:13Z
---

# Kovač (2026): On the Erdős problem #251

[[_index|..]]

[[kovac_2026_erdos_problem_251/theorem_1|theorem_1]]: Constructs integers g_n at least 2 with g_n = o(p_n) such that the sum of
p_n over g_1...g_n equals 1, a claimed counterexample to the
variable-denominator statement of Erdős's 1988 survey; the proof sketch here
is author-recorded and not independently reviewed.

***

ChatGPT 5.4 Pro (orchestrated by Vjeko Kovač), *On the Erdős problem
#251*, two-page note, undated in the text; hosted on the author's web page
at the University of Zagreb. The byline is the note's own; the PDF
metadata date is 15 April 2026 and the server reports Last-Modified
2026-04-15 11:01:47 GMT. The note carries no license statement.

The copy read for this card is the
hosted file: 260,418 bytes, as served at
<https://web.math.pmf.unizg.hr/~vjekovac/files/Erdos_problem_251.pdf> on
2026-09-17 (UTC). The note prints no license statement on either page, and the
hosting page (https://web.math.pmf.unizg.hr/~vjekovac/, read 2026-10-02) states
no copyright, license or terms of use; the term is unstated.

**Claim.** The note's abstract (p. 1) says: "We disprove the assertion that, if
$p_n$ is the $n$-th prime and $(g_n)_{n\ge1}$ is a sequence of integers
with $g_n\ge2$ and $g_n=o(p_n)$, then $\sum_{n=1}^{\infty}p_n/(g_1\cdots g_n)$
must be irrational. In fact, we construct such a sequence for which the
sum is exactly 1." This is the variable-denominator statement of Erdős's 1988
survey, whose p. 103 reads: "It seems reasonable to expect that
if $g_n\ge2$, $g_n/p_n\to0$ then $\sum_{n=1}^{\infty}p_n/g_1\ldots g_n$ (2) is
irrational"; the survey is filed as
[[erdos_1988_irrationality_certain_series_problems_results/_index|erdos_1988_irrationality_certain_series_problems_results]].
The constant sequence $g_n=2$, the irrationality of $\sum p_n/2^n$, is not
touched: the construction produces one particular sequence with sum $1$.
[[kovac_2026_erdos_problem_251/theorem_1|Theorem 1]]
carries the statement and a proof sketch.

**Provenance and standing.** The note was announced in the author's
comment of 15 April 2026 in the public discussion filed as
[[bloom_2026_erdos_problem_251_discussion/_index|bloom_2026_erdos_problem_251_discussion]],
which links a ChatGPT conversation and says: "I got ChatGPT 5.4 Pro figure out
the proof and write up the details with only minimal orchestration from my
side." A reply by another participant the same day reports "I ran standard
check which found no issues" with a link to another ChatGPT conversation, and
remarks that the argument gives more than $g_n=o(p_n)$; that is a forum remark
about an AI-run check, not a review. Standing here: **claimed, elementary,
non-refereed; no independent review is filed**.

**Monotonicity.** The author's comment adds: "It is possible that Erdős
also wanted $(g_n)$ to be increasing, but then it would be weird to
emphasize $g_n\geq2$ and switch the notation from $a_n$ to $g_n$ for this
particular problem in [Erdős's 1988 survey]." The construction neither
assumes nor produces a monotone sequence, so the theorems on monotone
denominators, Section 3 of Erdős's 1958 paper
([[erdos_1958_sur_certaines_series_valeur_irrationnelle_french/_index|card]];
$1<q_1\le q_2\le\cdots$ with a growth hypothesis, rational only when
$q_n=qp_n+1$ eventually) and Theorem 5.1 of Hančl–Tijdeman 2004, as
numbered in the authors' preprint
([[hancl_2004_irrationality_cantor_series/theorem_5_1|card]];
monotonic $a_n$ with $p_n=o(a_n^2)$, rational only when $p_n/(a_n-1)$ is
eventually constant), are untouched; whether Erdős meant nondecreasing
$g_n$ in (2) is not settled by the sources.

**Construction.** With $m_n=1+\lfloor\log\log(n+3)\rfloor$, choose $N$ so
that $1+\sum_{k=N}^{n-1}m_k<p_n$ for $n\ge N$, put $c_1=\cdots=c_N=1$,
choose $c_{n+1}$ as the unique element of $\{m_n,\dots,m_n+c_n-1\}$ with
$c_{n+1}\equiv-p_n\pmod{c_n}$, and set $g_n=(p_n+c_{n+1})/c_n$. The note
then argues that $g_n$ is an integer, $g_n\ge2$, $g_n=o(p_n)$, and
$p_n/(g_1\cdots g_n)=c_n/G_{n-1}-c_{n+1}/G_n$ with $G_n=g_1\cdots g_n$, so
that the partial sums telescope to $1-c_{M+1}/G_M\to1$. The only input about
primes is the prime number theorem, used through $p_n\sim n\log n$;
$p_n/(n\log\log n)\to\infty$ would suffice.

Source: <https://web.math.pmf.unizg.hr/~vjekovac/files/Erdos_problem_251.pdf>.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A counterexample pattern, not a consumed result, for the
termination demand of
[[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s TIF* as
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/_index|the hop_cancellation_chain lead]]
restates it. There the 2-adic seed $\nu(w)$ of a parity word is a series of
Mersenne deposits $(2^{g_j}-1)2^{e_j}3^{-O_{r_{j+1}}}$ at strictly increasing
scales (F2), and $\nu(w)$ is a nonnegative integer, the failure of TIF*,
exactly when eventually every deposit lands on a pending 1-bit, cancels it and
zeroes the next window, forever (F3, F4). The note performs such a perpetual
exact cancellation in a real series: writing $p_n=c_ng_n-c_{n+1}$ with slowly
growing carries $c_{n+1}$ chosen by a congruence modulo $c_n$, every term
$p_n/G_n=c_n/G_{n-1}-c_{n+1}/G_n$ telescopes, so an integer-numerator series
over the mixed radix $G_n=g_1\cdots g_n$ sums to exactly $1$. If the
construction is right, it shows that exact cancellation of every term is
easy to arrange when the radices are free; it says nothing about 2-adic
series, parity words or Collatz orbits, where the deposits and their scales
are fixed by the word.
The note is unrefereed and AI-generated by its byline.
