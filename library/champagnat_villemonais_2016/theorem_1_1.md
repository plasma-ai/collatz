---
name: champagnat_villemonais_2016/theorem_1_1
title: "Theorem 1.1: Assumption (A) and the explicit uniform exponential bound"
desc: |
  Theorem 1.1 (arXiv v2 page 2) with Assumption (A): (A1) and (A2)
  imply a probability measure alpha with
  ||P_mu(X_t in . | t < tau) - alpha||_TV <= 2(1 - c1 c2)^{floor(t/t0)} for
  every initial distribution mu; conversely uniform exponential convergence
  in total variation implies Assumption (A).
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T05:41:54Z
---

# Theorem 1.1: Assumption (A) and the explicit uniform exponential bound

[[champagnat_villemonais_2016/_index|Source digest]]

***

## Statement

Setting (§ 1, arXiv v2 pages 1–2). (Ω, (F_t)_{t≥0}, (X_t)_{t≥0},
(P_t)_{t≥0}, (P_x)_{x∈E∪{∂}}) is a time homogeneous Markov process with
state space E ∪ {∂}, where (E, 𝓔) is a measurable space and ∂ ∉ E;
P_µ(·) := ∫_{E∪{∂}} P_x(·) µ(dx) for a probability measure µ. The
process is absorbed at ∂: X_s = ∂ implies X_t = ∂ for all t ≥ s, so
τ_∂ := inf{t ≥ 0, X_t = ∂} is a stopping time. It is assumed that
τ_∂ < ∞ P_x-a.s. for all x ∈ E, and that for all t ≥ 0 and all x ∈ E,
P_x(t < τ_∂) > 0. The target is a probability measure α on E with

    lim_{t→+∞} P_µ(X_t ∈ A | t < τ_∂) = α(A)    (1.1)

for all probability measures µ on E and all A ∈ 𝓔, "where, in
addition, the convergence is exponential and uniform with respect to µ
and A"; such an α is the unique quasi-stationary distribution, the
unique probability measure with P_α(X_t ∈ · | t < τ_∂) = α(·) for all
t ≥ 0.

**Assumption (A)** (page 2). Some probability measure ν on E satisfies
two conditions. (A1), a minorization of the conditioned law at one fixed
time: for some t_0 > 0 and c_1 > 0, every x ∈ E has

          P_x(X_{t_0} ∈ · | t_0 < τ_∂) ≥ c_1 ν(·).

(A2), a comparison of survival probabilities at every time: for some
c_2 > 0, every x ∈ E and every t ≥ 0 have

          P_ν(t < τ_∂) ≥ c_2 P_x(t < τ_∂).

**Theorem 1.1** (page 2). Under Assumption (A) there is a probability
measure α on E such that every initial distribution µ satisfies

    ‖P_µ(X_t ∈ · | t < τ_∂) − α(·)‖_TV ≤ 2(1 − c_1c_2)^{⌊t/t_0⌋},  (1.2)

with ⌊t/t_0⌋ the integer part of t/t_0, ‖·‖_TV the total variation norm
and t_0, c_1, c_2 the constants of (A1) and (A2). In the other direction,
if the convergence in (1.1) is exponential in total variation and
uniform in µ, then Assumption (A) holds.

"Stronger versions of this theorem ... will be given in the next
sections" (page 3): the detailed version is
[[champagnat_villemonais_2016/theorem_2_1|Theorem 2.1]].

## Proof and use

**Read status: claims checked; proof not read.** The setting,
Assumption (A) and the theorem were read on the page image of arXiv v2
page 2 and compared with v1 page 2. Assumption (A) and the theorem read
identically; the setting differs in three places: v2 adds the clause on
exponential uniform convergence after (1.1), writes "unique" where v1
writes "universal" before "quasi-limiting distribution", and states the
almost-sure absorption as τ_∂ < ∞ P_x-a.s. for all x ∈ E where v1
writes τ_∂ < ∞ a.s. without the quantifier over x. The proof is that of
Theorem 2.1 in Sections 5.1–5.2 (v2 pages 29–38), not read. The
published PTRF version was not inspected.

Use. This is the statement the research pages call "the
Champagnat–Villemonais (A1)/(A2) import":
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/_index|survivor_qsd_diffusive_repose]]
intends to apply it to a conditioned walk modulo p once a
"block-Doeblin lemma" supplies (A1) and (A2), reading the bound (1.2)
as uniform convergence to the quasi-stationary distribution at a horizon
of order log p; that lemma is posed there as an obligation, not
established.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
names (A1) as a minorization and (A2) as survival-comparability. Both
readings of the labels match the print. Cautions: the paper's time
parameter is continuous, t ≥ 0, and the consumers' chains are
discrete-time; (A1) minorizes the *conditioned* law at the fixed time
t_0, not the unconditioned kernel; (A2) must hold for all t ≥ 0; the
theorem's α is a quasi-stationary distribution of the absorbed process,
and the constant in (1.2) is explicit only through c_1, c_2, t_0.
