---
name: berthe_holton_zamboni_2006_initial_powers/theorem_1_2
title: "Theorem 1.2: ind*(α) = 1 + ice(ω) for the characteristic sequence"
desc: |
  For the characteristic Sturmian sequence ω of slope α,
  ind*(α) = 1 + ice(ω); the Section 4.2 proof displays
  ice(ω) = lim sup (q_{k+1} + q_k − 2)/q_k, the initial-power numerator
  the corpus cites.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T19:23:15Z
---

# Theorem 1.2: ind*(α) = 1 + ice(ω) for the characteristic sequence

[[berthe_holton_zamboni_2006_initial_powers/_index|Source digest]]

***

## Statement

Let ω be the characteristic Sturmian sequence of slope α. Then

    ind*(α) = 1 + ice(ω).

Stated on page 2 and restated in Section 4.2 (page 17), transcribed from
the page-17 image. Here ice(ω) is the limit superior of the prefix powers
of the prefixes ω[0, n) of ω (page 4), and ind*(α) := ind*(X_α) is the
limit superior of the largest powers of factors of length n over the
Sturmian shift of slope α, with the known value
ind*(α) = 2 + lim sup_{k→∞} [a_k; a_{k−1}, ..., a_1] (page 5, credited to
earlier work), the a_k being the S-adic exponents with
α = [0; a_1 + 1, a_2, ...] (page 8).

The page-17 proof is the chain the corpus reads. From Corollary 3.5 with
every c_j = 0,

    ice(ω) = lim sup max( Σ_{j=1}^{k+1} a_j q_{j−1} / q_k,
                          1 + Σ_{j=1}^{k} a_j q_{j−1} / q_k )
           = lim sup Σ_{j=1}^{k+1} a_j q_{j−1} / q_k
           = lim sup (q_{k+1} + q_k − 2) / q_k
           = lim sup (1 + q_{k+1}/q_k)
           = 1 + lim sup [a_{k+1}; a_k, ..., a_1]
           = ind*(α) − 1.

The sum identity Σ_{j=1}^{k+1} a_j q_{j−1} = q_{k+1} + q_k − 2 follows
from a_j q_{j−1} = q_j − q_{j−2} for j ≥ 2 and a_1 q_0 = q_1 − 1 in the
page-8 convention (checked here; the page-17 proof cites only
Corollary 3.5 and displays the identity without a reference — it is the
first display of Lemma 3.4, page 15, with k replaced by k + 1). Page 17
adds that ice(ω) is finite if and only if the a_k are bounded, that
ice(ω) ≤ 3 if and only if all but finitely many a_k equal 1, in which
case α ∈ Q(θ) and ice(ω) = 1 + θ for θ the golden mean, and (page 18)
that the two shift preimages 0ω and 1ω have ice at most ice(ω), with
equality in the Fibonacci case and strict inequality for
α = [0; 3, 1, 3, 1, ...].

## Proof and use

**Read status: claims checked; proof read, not independently verified.**
The proof is the displayed chain above, resting on Corollary 3.5 and so
on Proposition 3.3, whose proof was read but not verified.

The corpus cites from this page, as prior art for a plateau it proves
from the floor identity outright, the numerator q_k + q_{k+1} − 2 of the
Section 4.2 chain, as the initial-power length of the characteristic
sequence at each rung
([[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583's Lemma P]],
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584's Lemma P]],
the latter on a refuted row);
the theorem's own conclusion, the relation between ice and ind*, has no
corpus consumer. Caution: the theorem is asymptotic (a limit superior);
the exact per-k statement — the length-q_k prefix repeats to length
exactly q_{k+1} + q_k − 2 and no further — is
[[berthe_holton_zamboni_2006_initial_powers/proposition_3_3|Proposition 3.3]]'s
converse specialized to c_j = 0, which is what a claim "for every
supercritical convergent rung" needs and where the corpus's locator
"Prop. 3.3 and section 4.2" correctly points.
