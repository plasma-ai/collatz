---
name: lopez_stoll_2021_divergent_rational_orbits/result_4
title: "Result 4: existence and irrationality of Φ_R(v) above criticality"
desc: |
  For an aperiodic word v with liminf h/ℓ > ln 2/ln 3, the real limit
  Φ_R(v) < −1 exists and Φ_R(v) ∉ Q_odd; page 15, proved by Lemmas 23 and
  26 (pages 27–29). The displayed statement the corpus refutes under the
  label "Result 1".
tags: []
sources: []
created: 2026-09-09T18:01:13Z
updated: 2026-10-07T08:23:04Z
---

# Result 4: existence and irrationality of Φ_R(v) above criticality

[[lopez_stoll_2021_divergent_rational_orbits/_index|Source digest]]

***

## Statement

Setting (pages 4–5, 7–8). For a finite or infinite word u over {0, 1},
Φ_R(u) is the real value of the conjugacy series −Σ_i 2^{d_i}/3^{i+1}
over the positions d_i of the 1's of u; for an aperiodic word v the
partial sums over prefixes decrease, so the limit Φ_R(v) exists or the
series diverges to −∞ (page 8); h and ℓ are the height and length of a
prefix. Section 3 (page 12) announces that its Results "are enumerated
in a different order from their proof in the text" and form part of a
chain of 58 lemmas beginning in Section 4.

**Result 4** (page 15). Let v be an aperiodic word whose lower limit
liminf_ℓ h/ℓ exceeds ln 2/ln 3. Then the series Φ_R(v) converges to a
real limit, that limit is below −1, and it lies outside Q_odd. The
print points to Lemmas 23 and 26 for the proof.

The two lemmas cited split the conclusion. **Lemma 23** (page 27) gives
the existence half: an aperiodic word v with liminf h/ℓ > ln 2/ln 3 has
a convergent series Φ_R(v), and its limit is below −1. **Lemma 26**
(page 29) gives the other half under the same hypothesis on v: the
orbit O(Φ_R(v)) has accumulation points. The step from accumulation
points to Φ_R(v) ∉ Q_odd is taken in the proof of Theorem 1 (page 29)
on the ground stated on pages 3–4: the orbit of ζ = Φ_R(v) is an
infinite set by Lemma 24, and an infinite orbit inside Q_odd has no
accumulation points (Monks–Yazinski [8], Lemma 3.2, as cited there).
Lemma 26's proof draws its accumulation point from the distinctness of
**Lemma 24** (page 28), the statement the corpus disputes (below),
quoted as printed: "Let v be an aperiodic word having the limit
ζ = Φ_R(v). The elements of trajectory T(ζ) are all different from each
other, so that orbit O(ζ) is an infinite set." Example 4 (page 15)
illustrates the result with words (0^n 1^m)_n of slope α = ln 2,
Φ_R(v) ≈ −24.17309.

## Proof and use

**Read status: claims checked; proofs not verified.** Result 4 was read
on the page image of page 15, Lemmas 23, 24 and 26 with the text of their
proofs on the page images of pages 27–29. Lemma 23's proof compares v
with the Sturmian word 1c_α for an irrational α between ln 2/ln 3 and the
lower limit and lifts by Lemma 22; Lemma 24's proof argues by parity of
denominators in the two cases ζ ∉ Q_odd and ζ ∈ Q_odd; Lemma 26's proof
applies Lemma 23 to suffixes and Lemma 24 for distinctness. None was
checked here.

In the corpus,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|L528's gap_b_parity_bit_event route]]
(section T15) quotes this displayed statement under the label "Result 1"
— the print's Result 1 (page 12) is the Sturmian-word statement about
Φ_R(1c_α) — and refutes it with explicit witnesses of its own; the
unnumbered "auxiliary lemma that supplies distinctness of the
pseudo-orbit terms" in which it locates the same parity/completion
confusion is Lemma 24 (page 28), whose ζ ∈ Q_odd case assumes that a
word whose real Φ-sum lies in Q_odd is that number's parity vector;
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|the lopez_stoll_criticality_import route]]
locates the same defect at the (15)–(16) bridge and identifies that
lemma as Lemma 24 in its Lemma-24 statement adjudication. This card
records what the print asserts and does not adjudicate the refutation.
Caution:
the hypothesis is on the lower limit of h/ℓ, and Q_odd here is the set of
rational 2-adic integers, so Φ_R(v) ∉ Q_odd allows Φ_R(v) rational with
even denominator; page 8 argues separately that an existing Φ_R(v) lies
outside Q ∖ Q_odd.
