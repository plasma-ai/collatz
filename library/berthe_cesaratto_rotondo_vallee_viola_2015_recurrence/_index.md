---
name: berthe_cesaratto_rotondo_vallee_viola_2015_recurrence
title: "Berthé–Cesaratto–Rotondo–Vallée–Viola (2015): Sturmian recurrence"
desc: |
  Berthé–Cesaratto–Rotondo–Vallée–Viola (2015): a probabilistic study of
  the recurrence function of Sturmian words; only Proposition 2 (author
  copy, page 3) is carded, the Morse–Hedlund formula R_alpha(n) = n − 1 +
  q_k + q_{k−1} for q_{k−1} <= n <= q_k − 1 restated with the paper's
  continuant conventions, which the retained L583 and L571 verification
  reports used as the external check of R_beta(N) = Lambda. The LNCS
  version is unread; no claim consumes the paper.
tags: []
sources: []
license: unstated
created: 2026-09-09T17:55:09Z
updated: 2026-10-07T19:22:47Z
---

# Berthé–Cesaratto–Rotondo–Vallée–Viola (2015): Sturmian recurrence

[[_index|..]]

[[berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/berthe_cesaratto_rotondo_vallee_viola_2015_recurrence.pdf|berthe_cesaratto_rotondo_vallee_viola_2015_recurrence.pdf]]: ...

[[berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/proposition_2|proposition_2]]: Proposition 2 (author copy, page 3), attributed to Morse and Hedlund:
for any Sturmian word of slope alpha the recurrence function is piecewise
affine, R_alpha(n) = n − 1 + q_k(alpha) + q_{k−1}(alpha) for every
integer n with q_{k−1}(alpha) <= n <= q_k(alpha) − 1, the q_k the
continuants of alpha with q_{−1} = 0, q_0 = 1.

***

## Source and access

Valérie Berthé, Eda Cesaratto, Pablo Rotondo, Brigitte Vallée, and Alfredo
Viola, *Recurrence function on Sturmian words: a probabilistic study*, in
Giuseppe F. Italiano, Giovanni Pighizzini and Donald T. Sannella (eds.),
*Mathematical Foundations of Computer Science 2015* (MFCS 2015, Milan, August
2015), Part I, Lecture Notes in Computer Science **9234**, Springer, 2015, pp.
116–128. DOI
[10.1007/978-3-662-48057-1_9](https://doi.org/10.1007/978-3-662-48057-1_9);
Crossref gives the editors, the pages and the ISBNs 978-3-662-48056-4 and
978-3-662-48057-1 but no volume number; the volume number is the HAL record
hal-01199096's, whose metadata give the series Lecture Notes in Computer
Science, volume 9234, pages 116–128. The inspected copy is the author copy on
Valérie Berthé's page, the file the corpus's two verification reports link
(`https://www.irif.fr/~berthe/Articles/mfcs.pdf`). Held as
[berthe_cesaratto_rotondo_vallee_viola_2015_recurrence.pdf](berthe_cesaratto_rotondo_vallee_viola_2015_recurrence.pdf):
442,157 bytes. It has 13 pages numbered 1–13 by the authors, pdfTeX, created 12
June 2015, with no LNCS header, copyright line or printed usage notice, and the
author's page states no terms (https://www.irif.fr/~berthe/, read 2026-10-02),
so its term is unstated; the statements below were read on its page images, and
page numbers are the author copy's (Proposition 2 is on page 3). The LNCS
version of record, with its pagination 116–128, and the HAL deposit hal-01199096
were not inspected. The paper belongs beside
[[berthe_holton_zamboni_2006_initial_powers/_index|Berthé–Holton–Zamboni
(2006)]], the Berthé card the same reports consume for the initial-power side of
the L583 and L584 plateau statements.

## Digest and reading status

The paper studies the recurrence function of a random Sturmian word:
with each Sturmian word of slope alpha it associates sequences of factor
lengths n at a given position relative to the continuants of alpha,
draws alpha uniformly in [0, 1], and gives the expectation and limit
density of the quotient S(alpha, n) = (R_alpha(n) + 1)/n along such a
sequence, at a fixed position (Theorem 1, the density for positions
other than 1/2) and for positions tending to 0 (Theorem 2); Section 4
sets out the proof strategy through the Perron–Frobenius operator of
the Gauss map, with one step deferred to an extended version. Only the
classical statement it recalls in Section 2 is consumed, and only that
section is carded.

Section 2, "The recurrence function of Sturmian words" (pages 2–3). For
an infinite word u over a finite alphabet, L_u(n) is its set of factors
of length n and p_u(n) = |L_u(n)| its complexity; Sturmian words are the
words with p_u(n) = n + 1 for every n >= 0, and Proposition 1 (Morse and
Hedlund) identifies the binary ones with the mechanical words
S(alpha, beta) and S̄(alpha, beta), given by floor and ceiling formulas,
for irrational alpha in ]0, 1[ and beta in [0, 1[. The waiting time
w_u(q, n) counts the letters u_k, k >= q, that must be read before
every factor of length n has appeared; u is uniformly recurrent if
each set {w_u(q, n) : q} is bounded, and the recurrence function is
R_u(n) := max_q w_u(q, n), so that every factor of length R_u(n)
contains all the factors of length n and R_u(n) is the least length
with this property; R_u(n) >= p_u(n) + n − 1. Every Sturmian word is
uniformly recurrent, and its recurrence function depends only on the
slope alpha, through the continuants q_k(alpha) of alpha = [m_1, m_2,
...], with q_{−1} = 0, q_0 = 1 and q_k = m_k q_{k−1} + q_{k−2}.
[[berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/proposition_2|Proposition
2]] (page 3), attributed to Morse and Hedlund [9]: for any Sturmian word
of slope alpha, R_alpha(n) is piecewise affine and
R_alpha(n) = n − 1 + q_k(alpha) + q_{k−1}(alpha) for any n in the
integer interval from q_{k−1}(alpha) to q_k(alpha) − 1. Proposition 3
(page 3) records liminf R_alpha(n)/n <= 3 for every irrational alpha and
the Morse–Hedlund almost-sure limsup statements; the paper's own
theorems were not read.

The corpus consumes Proposition 2 in two retained verification records,
both evidence pages rather than claim rows, and no claim cites the
paper.
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report|L583's
retained verification report]] -- subject 2 of the four-claim batch
report on the L584 card that L583 remints -- states that "the external
recurrence formula was checked against" this paper's Proposition 2,
linking the author copy: for h' <= N < h'' it gives R_beta(N) = Lambda.
In the report's restatement, beta = 1/log_2 3 is the slope of the
intercept-zero lower mechanical word, h/q < log_2 3 is a supercritical
convergent with next convergents h'/q' and h''/q'', N = h + h' − 2 and
Lambda = N + h'' + h' − 1; since the numerators h', h'' of consecutive
convergents of log_2 3 are consecutive continuants of its reciprocal
beta, Proposition 2 at q_{k−1} = h', q_k = h'' gives
R_beta(N) = N − 1 + h'' + h' = Lambda exactly on the report's range
h' <= N <= h'' − 1, and its table entry N = 82, Lambda = 230 at the rung
(19, 12) is the instance h' = 65, h'' = 84. The whole four-claim batch
original is preserved, with the same sentence, among the assets of
[[../wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification home]]. The L583 card itself imports the recurrence formula
from
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_index|L346's lemma
package]] as the Morse–Hedlund recurrence function and cites the 1940
original at
[[morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Morse–Hedlund
Theorem 10.1]], not this paper, which the reports used as an
independent restatement of the 1940 theorem.

**Read status: claims checked.** The definitions of Section 2 (page 2)
and Proposition 2 with the continuant conventions (page 3) were read
clause by clause on the page images of the author copy; Propositions 1
and 3 were read as context. The paper proves nothing about Proposition
2, which it attributes to Morse and Hedlund, and no proof is verified
here; Sections 3–4 and the LNCS version of record are unread. The
reports' range h' <= N < h'' and value Lambda agree with the print at
q_{k−1} = h', q_k = h''.

## Extracted result

- [[berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/proposition_2|Proposition 2: the Morse–Hedlund recurrence formula for Sturmian words]].
