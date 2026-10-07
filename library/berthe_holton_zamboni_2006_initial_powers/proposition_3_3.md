---
name: berthe_holton_zamboni_2006_initial_powers/proposition_3_3
title: "Proposition 3.3: the exact prefix powers of a Sturmian sequence"
desc: |
  The exact prefix power of a primitive word repeated at least twice at
  the start of a Sturmian sequence, from its S-adic digits, with the
  converse that every k realizes the first formula and every k with
  0 < c_k < a_k the second; with all c_j = 0 the characteristic
  sequence's longest q_k-periodic prefix has length q_{k+1} + q_k − 2.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T19:23:15Z
---

# Proposition 3.3: the exact prefix powers of a Sturmian sequence

[[berthe_holton_zamboni_2006_initial_powers/_index|Source digest]]

***

## Statement

Let w and r be as in Proposition 3.2 and let m, ω^{(m)}, and w^{(m)} be
as in its proof. Assume that r is the largest power of w which is a
prefix of ω. Then

    r = 1_{a_{k+2} = c_{k+2}} + ( Σ_{j=1}^{k+1} (a_j − c_j) q_{j−1} ) / q_k
                                if m = s_k − 1,
    r = 1 + ( Σ_{j=1}^{k} (a_j − c_j) q_{j−1} ) / ( q_k − c_k q_{k−1} )
                                if m = s_k − c_k − 1 with 0 < c_k < a_k,

where 1_{a_{k+2} = c_{k+2}} is 1 if a_{k+2} = c_{k+2} and 0 otherwise.

Conversely, for each k, ω begins in a cyclic permutation of
τ_0^{a_1} ∘ τ_1^{a_2} ∘ ··· ∘ τ_{k−1}^{a_k}(01) with prefix power
1_{a_{k+2} = c_{k+2}} + ( Σ_{j=1}^{k+1} (a_j − c_j) q_{j−1} ) / q_k, and
for each k such that 0 < c_k < a_k, ω begins in a cyclic permutation of
the word τ_0^{a_1} ∘ τ_1^{a_2} ∘ ··· ∘ τ_{k−1}^{a_k − c_k − 1}(01) with
prefix power 1 + ( Σ_{j=1}^{k} (a_j − c_j) q_{j−1} ) / ( q_k − c_k q_{k−1} ).

This is page 14 of the preprint, transcribed from the page image. The
context is Proposition 3.2 (page 13): ω is a Sturmian sequence with
S-adic expansion ω = T^{c_1} τ_0^{a_1} ∘ T^{c_2} τ_1^{a_2} ∘ ··· (τ_n
standing for τ_{n mod 2}, s_k = a_1 + ··· + a_k, ω^{(m)} the m-th
desubstituted sequence, pages 7–8), w is a primitive word with |w| ≥ 2
that is a prefix of ω to power r ≥ 2, and then w is a cyclic permutation
of τ_{i_1} ∘ ··· ∘ τ_{i_m}(01) with ω^{(m)} beginning in 01 or 10 to
power > ⌊r⌋ − 1 and m among the s_k − 1 or s_k − c_k − 1. The prefix power
of w in ω is the largest p with w^p a prefix, |w^p| = ⌈p|w|⌉ (page 4);
the q_k are the convergent denominators of α = [0; a_1 + 1, a_2, ...],
q_0 = 1, q_1 = a_1 + 1 (page 8).

Two readings, not printed clauses. First, the word length in the first
converse clause: as printed the word is τ_0^{a_1} ∘ ··· ∘ τ_{k−1}^{a_k}(01),
whose length by Lemma 3.4 is q_k + q_{k−1}, while the proof (page 15)
works with τ_0^{a_1} ∘ ··· ∘ τ_{k−1}^{a_k}(i), i = k mod 2, of length q_k
— the same as τ_0^{a_1} ∘ ··· ∘ τ_{k−1}^{a_k − 1}(īi), since
τ_{k−1}(i) = īi — and divides the common-prefix length by q_k, and
Proposition 3.2's case m = s_k − 1 has a_k − 1 copies of τ_{k−1}, as the
second clause's exponent a_k − c_k − 1 also does. The exponent a_k in the
first converse clause therefore reads as a_k − 1; the periodic-prefix
length r |w| = Σ_{j=1}^{k+1} (a_j − c_j) q_{j−1} + q_k 1_{a_{k+2} = c_{k+2}}
is unaffected. Whether the version of record prints the same exponent
was not checked. Second, the characteristic specialization the corpus
consumes: with every c_j = 0 the indicator vanishes (a_{k+2} ≥ 1) and the
second case is void, so for each k ≥ 1 the characteristic sequence begins
in its length-q_k prefix with prefix power exactly
Σ_{j=1}^{k+1} a_j q_{j−1} / q_k = (q_{k+1} + q_k − 2) / q_k (the sum
identity is Lemma 3.4, displayed again in Section 4.2): its longest
q_k-periodic prefix has length exactly q_{k+1} + q_k − 2. For the
Fibonacci characteristic sequence 0100101001001··· with q_k = 1, 2, 3,
5, ... the 2-periodic prefix is 010 (length 3 = 3 + 2 − 2) and the
3-periodic prefix is 010010 (length 6 = 5 + 3 − 2), a hand check made
here, not in the paper.

## Proof and use

**Read status: claims checked; proof read, not independently verified.**
The proof (pages 15–16) computes, through Lemma 2.4 (for sequences
starting with different letters the images under a composition τ of the
τ_i share a common prefix of length exactly |τ(01)| − 2) and Lemma 3.4,
the longest common prefix of ω with the periodic sequence built from its
S-adic prefix in each of the two cases; the converse holds because the
length formulas do not depend on r or m.

The corpus cites the characteristic specialization as prior art for the
word side of
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583's Lemma P]]
and
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584's Lemma P]]
(the latter on a refuted row; both prove the fixed-phase plateau from the
floor identity outright, with no import consumed as a premise):
with q_k = h and q_{k+1} = h' the denominators of consecutive convergents
of β = log_3 2, the characteristic sequence c_β — the corpus's canonical
word W with its first letter removed — agrees with an h-periodic word
exactly through length h + h' − 2. The corpus supplies the rest itself:
that the period word is the aligned mid-cell profile of L363, the
fixed-phase defect count for W[0, L) (W(0) = 0 against the profile's 1),
and the all-phase Hamming minima at the swept rungs only. Cautions: the
proposition speaks of one word, the prefix itself, and its exact power,
not of agreement with an arbitrary rotation; the "largest power" clause
is what yields the disagreement at the next letter; and a consumer who
uses the a_j must honor the page-8 convention a_1 = first partial
quotient − 1, which the corpus, using only the q's, does not touch.
