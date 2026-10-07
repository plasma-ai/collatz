---
name: berthe_holton_zamboni_2006_initial_powers
title: "Berthé–Holton–Zamboni (2006): initial powers of Sturmian sequences"
desc: |
  Berthé–Holton–Zamboni (2006): the initial critical exponent of a
  Sturmian sequence from its Ostrowski S-adic expansion; the
  characteristic sequence begins in its length-q_k standard prefix
  repeated to length exactly q_{k+1} + q_k − 2.
tags: []
sources: []
license: unstated
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T20:08:07Z
---

# Berthé–Holton–Zamboni (2006): initial powers of Sturmian sequences

[[_index|..]]

[[berthe_holton_zamboni_2006_initial_powers/berthe_holton_zamboni_2006_initial_powers.pdf|berthe_holton_zamboni_2006_initial_powers.pdf]]: ...

[[berthe_holton_zamboni_2006_initial_powers/proposition_3_3|proposition_3_3]]: The exact prefix power of a primitive word repeated at least twice at
the start of a Sturmian sequence, from its S-adic digits, with the
converse that every k realizes the first formula and every k with
0 < c_k < a_k the second; with all c_j = 0 the characteristic
sequence's longest q_k-periodic prefix has length q_{k+1} + q_k − 2.

[[berthe_holton_zamboni_2006_initial_powers/theorem_1_2|theorem_1_2]]: For the characteristic Sturmian sequence ω of slope α,
ind*(α) = 1 + ice(ω); the Section 4.2 proof displays
ice(ω) = lim sup (q_{k+1} + q_k − 2)/q_k, the initial-power numerator
the corpus cites.

***

## Source and access

Valérie Berthé, Charles Holton and Luca Q. Zamboni, *Initial powers of
Sturmian sequences*, Acta Arithmetica **122** (2006), no. 4, 315–347. DOI
[10.4064/aa122-4-1](https://doi.org/10.4064/aa122-4-1). The issue, page
range and DOI come from Crossref and the publisher's article record; the
inspected copy shows none of them.

The inspected copy is the author preprint on Berthé's publication page
(`https://www.irif.fr/~berthe/Articles/sturm15.pdf`, listed there as
"Initial powers of Sturmian words, Acta Arithmetica 122 (2006), 315–347";
27 pages with the preprint's own pagination 1–27; pdfTeX file dated 23
October 2005; the first page carries the title, the 1991 MSC line
"Primary 37B10; Secondary 37A25,11J70,68R15" and NSF grant
acknowledgments). Page numbers below refer to this copy. The version of
record was not inspected — the publisher sells it, the free Polish
digital library does not carry volume 122, and no arXiv version was
located — so statement numbering and wording in print may differ from
the preprint. Held as
[berthe_holton_zamboni_2006_initial_powers.pdf](berthe_holton_zamboni_2006_initial_powers.pdf):
318,900 bytes. The copy carries no printed usage notice, and no redistribution
license has been verified; as an author preprint it has no publisher page, and
its term is unstated.

## Digest and reading status

A Sturmian sequence ω ∈ {0, 1}^N of irrational slope α ∈ (0, 1) (the
density of the letter 1) is the coding of a point of [−α, 1 − α] under
one of two two-interval exchanges R_α, R̃_α, rotations by α (pages 2–3);
the characteristic sequence of slope α is the coding of the intercept 0,
the unique left-special sequence of the shift X_α, whose two shift
preimages 0ω and 1ω code −α and 1 − α (pages 3 and 17). The initial
critical exponent ice(ω) is the limit superior of the prefix powers of
the prefixes ω[0, n) (page 4), where the prefix power of a word w in ω is
the largest p with w^p a prefix of ω, w^p = w^{⌊p⌋}u with u the prefix of
w of length ⌈(p − ⌊p⌋)|w|⌉, so |w^p| = ⌈p|w|⌉; ind*(ω) is the limit
superior of the largest powers of factors of length n, and for X_α the
known value is ind*(α) = 2 + lim sup [a_k; a_{k−1}, ..., a_1] (page 5).
Every Sturmian sequence has a unique S-adic representation
ω = T^{c_1} ∘ τ_0^{a_1} ∘ T^{c_2} ∘ τ_1^{a_2} ∘ T^{c_3} ∘ τ_0^{a_3} ∘ ···
with τ_0: 0 ↦ 0, 1 ↦ 01, τ_1: 0 ↦ 10, 1 ↦ 1, T the shift, a_k ≥ c_k ≥ 0,
a_k ≥ 1 for k ≥ 2, and c_k = a_k forcing c_{k−1} = 0 (pages 1–2 and
Sections 2.3–2.4); the (c_k) are the Ostrowski digits of the intercept,
and the characteristic sequence has every c_k = 0. The continued-fraction
convention is fixed on page 8: α = [0; a_1 + 1, a_2, a_3, ...], p_0 = 0,
q_0 = 1, p_1 = 1, q_1 = a_1 + 1, p_k = a_k p_{k−1} + p_{k−2},
q_k = a_k q_{k−1} + q_{k−2}, so the q_k are the ordinary denominators of
the convergents of the slope while a_1 is one less than the first partial
quotient; τ_n abbreviates τ_{n mod 2}, s_k = a_1 + ··· + a_k, and ω^{(n)}
is the n-th desubstituted sequence. Section 2.5 conjugates (X_α, T) to
the Ostrowski odometer (Proposition 2.8), and Section 2.6 characterizes
the primitive substitutive Sturmian sequences (Proposition 2.11:
quadratic slope and intercept in Q(α)).

Section 3 computes initial powers exactly. Lemma 3.1 and Proposition 3.2
(pages 13–14) trace a prefix power r ≥ 2 of a primitive word w back to a
prefix power of 01 or 10 in some ω^{(m)} with m = s_k − 1 or
m = s_k − c_k − 1;
[[berthe_holton_zamboni_2006_initial_powers/proposition_3_3|Proposition 3.3]]
(page 14) gives r exactly, Σ_{j=1}^{k+1} (a_j − c_j) q_{j−1} / q_k (plus
one when a_{k+2} = c_{k+2}) in the first case and
1 + Σ_{j=1}^{k} (a_j − c_j) q_{j−1} / (q_k − c_k q_{k−1}) in the second,
with a converse that every k realizes the first and every k with
0 < c_k < a_k the second; Lemma 3.4
(page 15) supplies the lengths |τ_0^{a_1} ∘ ··· ∘ τ_{k−1}^{a_k}(i)| = q_k
and |τ_0^{a_1} ∘ ··· ∘ τ_{k−1}^{a_k}(iī)| = q_k + q_{k−1} =
2 + Σ_{j=1}^k a_j q_{j−1}, and Corollary 3.5 (page 16) states ice(ω) as
the limit superior of the maximum of the two expressions, the first
without its indicator. Section 4.2 (page 17) proves
[[berthe_holton_zamboni_2006_initial_powers/theorem_1_2|Theorem 1.2]]:
for the characteristic sequence, ind*(α) = 1 + ice(ω), by the displayed
chain ice(ω) = lim sup Σ_{j=1}^{k+1} a_j q_{j−1}/q_k =
lim sup (q_{k+1} + q_k − 2)/q_k = 1 + lim sup q_{k+1}/q_k; it is finite
exactly when the a_k are bounded, and ice(ω) ≤ 3 exactly when all but
finitely many a_k equal 1. Theorem 1.1 (page 2, proved in Section 5)
characterizes the slopes admitting a Sturmian sequence with ice = 2;
Proposition 4.1 (page 18) gives a "keep one" sequence with ice ≤ 1 + θ
(θ the golden mean) for every slope; Section 4.4 treats the Fibonacci
shift. None of these is consumed.

What the corpus cites is the initial-power length of the
characteristic sequence: Proposition 3.3's converse with every c_j = 0
(so the indicator 1_{a_{k+2} = c_{k+2}} vanishes, a_{k+2} ≥ 1) says that
for each k ≥ 1 the characteristic sequence begins in its length-q_k
standard prefix to prefix power exactly (q_{k+1} + q_k − 2)/q_k — its
longest q_k-periodic prefix has length exactly q_{k+1} + q_k − 2, the
numerator displayed in the Section 4.2 chain.
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583's Lemma P]]
and
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584's Lemma P]]
(L584 refuted as stated, its surviving core carried by L583) cite this as
prior art for the word side of their plateau statements: with h, h'
the denominators of consecutive convergents of the slope β = log_3 2
(the corpus's rungs (h, q), (h', q') are the convergents h/q, h'/q' of
log_2 3), the shifted window W[1 : 1 + L) of the canonical word — the
characteristic sequence of slope β, W itself being its shift preimage
0c_β — is periodic with period h for every L ≤ h + h' − 2 and not for
L = h + h' − 1. Their statement blocks call the result imported for the
word side and claim no novelty for the word-side repetition; both
standing paragraphs record that the fixed-phase plateau is proved from
the floor identity outright, with no import consumed as a premise. L584
claimed the exact phase and defect translation as its own; L583 scopes
the all-phase endpoint exactness to the machine-swept rungs.
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report|L583's retained verification report]]
(subject 2 of the four-claim batch report, whose subject was the L584
card and whose whole readable copy is preserved among L571's
verification assets) records the limit exactly: the paper supplies the
characteristic numerator q_k + q_{k+1} − 2 and does not state the
all-phase Hamming minima, which stay scoped to the machine-swept rungs.

**Read status: claims checked.** The definitions of ice, prefix power and
ind* (pages 4–5), the S-adic and continued-fraction conventions (pages
1–2 and 8), Proposition 3.3 (page 14, on the page image), Lemma 3.4 and
Corollary 3.5 (pages 15–16, text layer) and Section 4.2 with Theorem 1.2
(page 17, on the page image) were read clause by clause in the preprint.
The proofs are not verified, and the preprint's converse clause of
Proposition 3.3 is recorded on its result page with an exponent that
disagrees with its own proof by one. The version of record is unread.

## Extracted results

- [[berthe_holton_zamboni_2006_initial_powers/proposition_3_3|Proposition 3.3: the exact prefix powers of a Sturmian sequence]].
- [[berthe_holton_zamboni_2006_initial_powers/theorem_1_2|Theorem 1.2: ind*(α) = 1 + ice(ω) for the characteristic sequence]].
