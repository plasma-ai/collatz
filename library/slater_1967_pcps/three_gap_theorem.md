---
name: slater_1967_pcps/three_gap_theorem
title: "Three gap theorem as carried by Alessandri–Berthé"
desc: |
  The three gap (return-time) theorem as the held Alessandri-Berthe
  survey states it in Slater's notation: for irrational alpha in (0, 1)
  and beta in (0, 1/2), the gaps between successive j with {j alpha} <
  beta take at most three values, one the sum of the other two, namely
  q_k, q_{k+1} - m q_k and q_{k+1} - (m - 1) q_k for the continued
  fraction data of alpha and the expansion beta = m eta_k + eta_{k+1} +
  psi, with frequencies. Unread against Slater's print.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T19:40:38Z
---

# Three gap theorem as carried by Alessandri–Berthé

[[slater_1967_pcps/_index|Source digest]]

***

## Statement

Carrier. Section 4, "The three gap theorem", of the held survey
[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé (1998)]]
(author-copy pages 13–14), which says "The formulation of the three gap
theorem quoted below is due to Slater. Following the notation of [51]
[this paper], let k_i be the sequence of integers k satisfying
kα < β [sic]. Then any difference k_{i+1} − k_i is called a gap.
Moreover, the frequency of a gap is defined as its frequency in the
sequence of the successive gaps (k_{i+1} − k_i)_{i∈N}." The theorem
itself puts the fractional part {αj} in this condition.

**Three gap theorem** (quoted from the carrier, author-copy pages 13–14):

> Let α be an irrational number in ]0, 1[ and let β ∈ ]0, 1/2[. The gaps
> between the successive integers j such that {αj} < β take at most
> three values, one being the sum of the other two.
>
> More precisely, let (p_k/q_k)_{k∈N} and (c_k)_{k∈N} be the sequences
> of the convergents and partial quotients associated to α in its
> continued fraction expansion. Let η_k = (−1)^k(q_kα − p_k). There
> exists a unique expression for β of the form
>
>     β = mη_k + η_{k+1} + ψ,
>
> with k ≥ 0, 0 < ψ ≤ η_k, and if k = 0, 1 ≤ m ≤ c_1 − 1, otherwise,
> 1 ≤ m ≤ c_{k+1}. Then, the gaps between two successive j such that
> {jα} ∈ [0, β[ satisfy the following:
>
> - the gap q_k has frequency (m − 1)η_k + η_{k+1} + ψ,
> - the gap q_{k+1} − mq_k has frequency ψ,
> - the gap q_{k+1} − (m − 1)q_k has frequency η_k − ψ.

Remarks quoted from the carrier. For irrational α, "by density of the
sequence ({nα})_{n∈N}, this theorem still holds when considering the
gaps between the successive integers k such that {αk} ∈ I, where I
denotes any interval of the unit circle of length β." The third gap,
the largest, can have frequency 0, when η_k = ψ, so it need not appear
at all; the other two gaps always appear, infinitely often, and "are
shown to be equal to the smallest positive integers l_1 and l_2 such
that {l_1α} < β and {l_2α} > 1 − β (see [51])." The study of the
rational case proves the equivalence between the three distance and the
three gap theorems, "as observed by Slater [51] in the case of an open
interval and by Langevin, for any interval, in [35]." The survey
attributes the theorem's first proof to Slater's 1950 paper ([49]) and
cites Florek ([25]) and others for further proofs.

## Proof and use

**Read status: unread.** Slater's paper is not held and none of its
text was read; the statement above is the survey's, read on the text
layer of the held Alessandri–Berthé PDF. Whether Slater's print states
the theorem with the hypothesis β < 1/2, for one-sided or two-sided
sequences, with the position-free form, or with these frequencies, is
unverified. No proof is verified.

Use. The corpus's reading -- return times of {nθ + γ} to any interval
take at most three values, one the sum of the other two, determined by
the continued-fraction data of θ and the interval's length alone,
uniformly in the interval's position and hence in γ -- on
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/slater_return_times/_index|slater_return_times]]
and
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/stratum_closure_chain/_index|stratum_closure_chain]]
is this theorem read through the carrier's density remark (returns to
an interval of length β at any position are gaps of the sequence
{kα − γ′} for a shifted intercept) and with the length hypothesis
dropped; those pages consume it at no strength (tier-0 literature
context, "connected to (R-b) nowhere").
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
uses the shape only, as classical context for its self-contained Lemma
GS: at most three values for any interval, degenerating to two at the
special length η_m, which matches the carrier's remark that the largest
gap may have frequency zero. Cautions: the gap values q_k,
q_{k+1} − mq_k, q_{k+1} − (m − 1)q_k depend on β through the expansion
β = mη_k + η_{k+1} + ψ, so "set by the CF data and the interval length"
means through that expansion; the frequencies are asymptotic
frequencies, not uniform-in-position counts; and the carrier's
hypothesis β ∈ ]0, 1/2[ is absent from the corpus pages.
