---
name: champagnat_villemonais_2016/theorem_2_1
title: "Theorem 2.1: six equivalent conditions for uniform QSD convergence"
desc: |
  Theorem 2.1 (arXiv v2 pages 6-7): Assumption (A), the apparently weaker
  (A') and the stronger (A'') are equivalent to uniform exponential
  convergence of the conditioned law in total variation (iv), to the same
  for Dirac initial laws (v), and to integrability in time of the
  supremum deviation (vi); alpha is then the unique quasi-stationary
  distribution, and under (A') the bound is 2(1 - c1 c2)^{floor(t/t0)}.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T19:24:25Z
---

# Theorem 2.1: six equivalent conditions for uniform QSD convergence

[[champagnat_villemonais_2016/_index|Source digest]]

***

## Statement

Setting and Assumption (A) with (A1), (A2) are as on
[[champagnat_villemonais_2016/theorem_1_1|Theorem 1.1]]
(arXiv v2 pages 1–2). Section 2.1 (pages 5–6) adds two further
assumptions.

**Assumption (A′)** (page 6). In place of the one reference measure ν
of (A), a probability measure ν_{x_1,x_2} on E is attached to each pair
of points x_1, x_2 ∈ E, and conditions shaped like (A1) and (A2) are
asked of the pairs, with constants that do not depend on the pair:
  (A1′) one time t_0 > 0 and one constant c_1 > 0 serve every pair
        x_1, x_2 ∈ E, the law at time t_0 conditioned on survival
        from each of the two points dominating c_1 times the pair's
        measure,

        P_{x_i}(X_{t_0} ∈ · | t_0 < τ_∂) ≥ c_1 ν_{x_1,x_2}(·),  i = 1, 2;

  (A2′) one constant c_2 > 0 serves every pair x_1, x_2 ∈ E and every
        t ≥ 0, survival from the pair's measure being compared with the
        best survival probability over all starting points of E,

        P_{ν_{x_1,x_2}}(t < τ_∂) ≥ c_2 sup_{x∈E} P_x(t < τ_∂).

**Assumption (A″)** (page 6). Condition (A1) of Assumption (A) holds,
together with
  (A2″) every probability measure µ on E has c_2(µ) > 0, where c_2(µ)
        is the infimum, over all t ≥ 0 and all probability measures ρ
        on E (the set M_1(E)), of the ratio of the survival
        probabilities from µ and from ρ,

        c_2(µ) := inf_{t≥0, ρ∈M_1(E)} P_µ(t < τ_∂) / P_ρ(t < τ_∂).

**Theorem 2.1** (pages 6–7). For the absorbed process of the setting,
the six conditions (i)–(vi) below are equivalent to one another.
  (i) Assumption (A) holds.
  (ii) Assumption (A′) holds.
  (iii) Assumption (A″) holds.
  (iv) Some probability measure α on E and some constants C, γ > 0
       bound the total variation distance between the conditioned law
       and α by a decaying exponential, uniformly in the initial
       distribution µ on E:

      ‖P_µ(X_t ∈ · | t < τ_∂) − α(·)‖_TV ≤ Ce^{−γt}  for all t ≥ 0.  (2.1)

  (v) The bound of (iv), with some probability measure α on E and some
      constants C, γ > 0, holds along the Dirac initial laws alone, that
      is for every starting point x ∈ E:

      ‖P_x(X_t ∈ · | t < τ_∂) − α(·)‖_TV ≤ Ce^{−γt}  for all t ≥ 0.

  (vi) For some probability measure α on E, the deviation of the
       conditioned law from α, taken at its worst over the starting
       point, is integrable in time:

      ∫_0^∞ sup_{x∈E} ‖P_x(X_t ∈ · | t < τ_∂) − α(·)‖_TV dt < ∞.  (2.2)

When these hold, the measure α of (iv)–(vi) is the process's unique
quasi-stationary distribution. When (A′) holds, (iv) holds in the
explicit form (2.3), with t_0, c_1 from (A1′) and c_2 from (A2′): every
initial distribution µ on E and every t ≥ 0 satisfy

    ‖P_µ(X_t ∈ · | t < τ_∂) − α(·)‖_TV ≤ 2(1 − c_1c_2)^{⌊t/t_0⌋}.  (2.3)

"This result and the others of this section are proved in Section 5."
Corollary 2.2 (page 7): under (i)–(vi), for all probability measures
µ_1, µ_2 on E and t > 0,
‖P_{µ_1}(X_t ∈ · | t < τ_∂) − P_{µ_2}(X_t ∈ · | t < τ_∂)‖_TV ≤
(1 − c_1c_2)^{⌊t/t_0⌋} ‖µ_1 − µ_2‖_TV / (c_2(µ_1) ∧ c_2(µ_2)). Remark 1:
e^{−λ_0 t} ≤ sup_{ρ∈M_1(E)} P_ρ(t < τ_∂) ≤ e^{−λ_0 t}/c_2(α) (2.4), and
the proof allows c_2(α) = sup_{s>0} exp(−λ_0 s − Ce^{(λ_0−γ)s}/(1 − e^{−γs}))
(2.5) with C, γ from (2.1).

Version note. In v1 (page 7) the last sentence of the theorem reads "if
either Assumption (A) or Assumption (A′) is satisfied, then (iv) holds
with the explicit bound" followed by the display (2.3); v2 reads "if
Assumption (A′) is satisfied, then (iv) holds with the explicit bound".
Since (A) is the case ν_{x_1,x_2} ≡ ν of (A′) with the same t_0, c_1,
c_2 ((A2) holds for every x ∈ E, hence against sup_x P_x(t < τ_∂)), the
explicit bound under (A) alone is Theorem 1.1's (1.2) in both versions,
and the wording change does not alter it.

## Proof and use

**Read status: claims checked; proof not read.** Assumptions (A′) and
(A″), the theorem, Corollary 2.2 and Remark 1 were read on the page
images of arXiv v2 pages 6–7 and compared with v1 pages 6–7. The proof
occupies Sections 5.1–5.2 (v2 pages 29–38) and was not read; the
published version was not inspected.

Use. The research consumers cite the paper through its labels: the
"(A1)/(A2) import" of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/_index|survivor_qsd_diffusive_repose]]
is the direction (i) ⇒ (iv) with the explicit bound, intended for a
conditioned walk modulo p once a block-Doeblin lemma (posed there as an
obligation) supplies (A1) and (A2); the "minorization (A1) and
survival-comparability (A2)" of
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
are (A1) and (A2) as printed. Cautions: the statements are for a
continuous-time absorbed Markov process on a general measurable state
space; the equivalences say nothing about how to verify (A1)–(A2) on a
particular finite matrix, and (A2) ranges over all t ≥ 0; the explicit
bound in (2.3) is stated under (A′) in v2.
