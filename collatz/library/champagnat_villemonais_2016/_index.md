---
name: library/champagnat_villemonais_2016
title: "Champagnat–Villemonais (2016): exponential QSD convergence"
desc: |
  Champagnat-Villemonais (2016): for an absorbed Markov process, Assumption
  (A) - a conditional minorization (A1) P_x(X_{t0} in . | t0 < tau) >= c1 nu
  and a survival comparison (A2) P_nu(t < tau) >= c2 P_x(t < tau) - is
  equivalent to uniform exponential convergence of the conditioned law to a
  unique quasi-stationary distribution in total variation, with the bound
  2(1 - c1 c2)^{floor(t/t0)} (Theorems 1.1 and 2.1). Read in arXiv v2; the
  PTRF print is not held.
tags: []
sources: []
license:
  champagnat_villemonais_2016_arxiv_v1.pdf: reserved
  champagnat_villemonais_2016_arxiv_v2.pdf: reserved
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Champagnat–Villemonais (2016): exponential QSD convergence

[[library/_index|..]]

[[library/champagnat_villemonais_2016/champagnat_villemonais_2016_arxiv_v1.pdf|champagnat_villemonais_2016_arxiv_v1.pdf]]: ...

[[library/champagnat_villemonais_2016/champagnat_villemonais_2016_arxiv_v2.pdf|champagnat_villemonais_2016_arxiv_v2.pdf]]: ...

[[library/champagnat_villemonais_2016/theorem_1_1|theorem_1_1]]: Theorem 1.1 (arXiv v2 page 2) with Assumption (A): (A1) and (A2)
imply a probability measure alpha with
||P_mu(X_t in . | t < tau) - alpha||_TV <= 2(1 - c1 c2)^{floor(t/t0)} for
every initial distribution mu; conversely uniform exponential convergence
in total variation implies Assumption (A).

[[library/champagnat_villemonais_2016/theorem_2_1|theorem_2_1]]: Theorem 2.1 (arXiv v2 pages 6-7): Assumption (A), the apparently weaker
(A') and the stronger (A'') are equivalent to uniform exponential
convergence of the conditioned law in total variation (iv), to the same
for Dirac initial laws (v), and to integrability in time of the
supremum deviation (vi); alpha is then the unique quasi-stationary
distribution, and under (A') the bound is 2(1 - c1 c2)^{floor(t/t0)}.

***

## Source and access

Nicolas Champagnat and Denis Villemonais, *Exponential convergence to
quasi-stationary distribution and Q-process*, Probability Theory and
Related Fields **164** (2016), no. 1–2, 243–283, DOI
[10.1007/s00440-014-0611-7](https://doi.org/10.1007/s00440-014-0611-7)
(Crossref: published online 10 January 2015, in print February 2016).
The journal version is not held and was not inspected; its numbering
and page positions are unverified here. arXiv:1404.1349 [math.PR] has
two versions: v1 of 4 April 2014 (46 pages), whose first page is stamped
"arXiv:1404.1349v1 [math.PR] 4 Apr 2014", and v2 of 23 December 2014
(48 pages), stamped "arXiv:1404.1349v2 [math.PR] 23 Dec 2014" (the
compiled date line reads "December 25, 2014"; v1's reads "December 3,
2024", an arXiv re-rendering date). Both are held: the inspected v2, the
later revision, in which every statement below was read, and v1,
compared at the consumed statements only. Held as
[champagnat_villemonais_2016_arxiv_v2.pdf](champagnat_villemonais_2016_arxiv_v2.pdf):
508,574 bytes, SHA-256
`eefa90422eb9215b652dac619f27a7fa8f7217d72cd439eac2e4dcaf48dd7366`. Held
as [champagnat_villemonais_2016_arxiv_v1.pdf](champagnat_villemonais_2016_arxiv_v1.pdf):
501,101 bytes, SHA-256
`220589a36b624757ef46c94a74bbfd02d29742e5dc659961360227a1715b087e`. The
arXiv record names arXiv's non-exclusive distribution license for both
versions (arXiv:1404.1349), every other right reserved. Page numbers below
are v2's. The arXiv copies carry no printed usage notice.

## Digest and reading status

Setting (§ 1, pages 1–2). A time homogeneous Markov process
(Ω, (F_t)_{t≥0}, (X_t)_{t≥0}, (P_t)_{t≥0}, (P_x)_{x∈E∪{∂}}) with state
space E ∪ {∂}, (E, 𝓔) a measurable space and ∂ ∉ E; the process is
absorbed at ∂ (X_s = ∂ implies X_t = ∂ for all t ≥ s), so
τ_∂ := inf{t ≥ 0, X_t = ∂} is a stopping time; it is assumed that
τ_∂ < ∞ P_x-a.s. for all x ∈ E and that P_x(t < τ_∂) > 0 for all
t ≥ 0 and x ∈ E. The first goal is to show that Assumption (A) is
necessary and sufficient for a unique quasi-limiting distribution α,
lim_{t→∞} P_µ(X_t ∈ A | t < τ_∂) = α(A) for all µ and A (1.1), with
exponential convergence uniform in µ and A; α is then the unique
quasi-stationary distribution (P_α(X_t ∈ · | t < τ_∂) = α).

Assumption (A) (page 2): there exists a probability measure ν on E
such that (A1) there exist t_0, c_1 > 0 with
P_x(X_{t_0} ∈ · | t_0 < τ_∂) ≥ c_1 ν(·) for all x ∈ E, and (A2) there
exists c_2 > 0 with P_ν(t < τ_∂) ≥ c_2 P_x(t < τ_∂) for all x ∈ E and
t ≥ 0.
[[library/champagnat_villemonais_2016/theorem_1_1|Theorem 1.1]] (page
2): (A) implies a probability measure α with
‖P_µ(X_t ∈ · | t < τ_∂) − α(·)‖_TV ≤ 2(1 − c_1c_2)^{⌊t/t_0⌋} (1.2) for
every initial distribution µ, and conversely uniform exponential
convergence in total variation in (1.1) implies (A). Proposition 1.2
(page 3): the limit µ(η) = lim e^{λ_0 t} P_µ(t < τ_∂) exists uniformly in
µ, with η positive on E, where P_α(t < τ_∂) = e^{−λ_0 t} (1.3). Theorem
1.3 (page 3): (A) implies that the Q-process Q_x(A) = lim P_x(A | t < τ_∂)
is a well defined E-valued homogeneous Markov process with unique
invariant distribution β(dx) = η(x)α(dx)/∫η dα and
‖Q_x(X_t ∈ ·) − β‖_TV ≤ 2(1 − c_1c_2)^{⌊t/t_0⌋}. § 2.1 (pages 5–6)
comments on (A): on a Polish space (A1) forces fast return to a compact
set; (A2) says the best non-absorption probability has the order of
that from ν, and holds when inf_{y∈A} P_y(t < τ_∂) ≥ c′_2 sup_x
P_x(t < τ_∂) for some A with ν(A) > 0; it introduces Assumption (A′)
(a family ν_{x_1,x_2} with (A1′) and (A2′) against sup_x P_x(t < τ_∂))
and Assumption (A″) ((A1) together with (A2″): c_2(µ) := inf_{t≥0,
ρ∈M_1(E)} P_µ(t < τ_∂)/P_ρ(t < τ_∂) > 0 for every probability µ).
[[library/champagnat_villemonais_2016/theorem_2_1|Theorem 2.1]] (pages
6–7): (i) (A), (ii) (A′), (iii) (A″), (iv) uniform exponential
convergence Ce^{−γt} for all initial laws (2.1), (v) the same for Dirac
initial laws, and (vi) ∫_0^∞ sup_x ‖P_x(X_t ∈ · | t < τ_∂) − α‖_TV dt < ∞
(2.2) are equivalent; α is then the unique quasi-stationary
distribution, and under (A′) the explicit bound (2.3) holds. Corollary
2.2 (page 7) bounds the distance between two conditioned laws by
(1 − c_1c_2)^{⌊t/t_0⌋}‖µ_1 − µ_2‖_TV/(c_2(µ_1) ∧ c_2(µ_2)); Remark 1
gives (2.4)–(2.5) for c_2(α). Section 3 (the Q-process, Theorem 3.1),
Section 4 (applications: generalized birth and death processes,
multi-dimensional and infinite-dimensional population models, neutron
transport) and Sections 5–6 (proofs) were not read beyond their
headings; the introduction's literature survey (pages 3–5) was read on
the text layer.

Version differences at the consumed statements. v1's Theorem 2.1 ends
"if either Assumption (A) or Assumption (A′) is satisfied, then (iv)
holds with the explicit bound (2.3)"; v2 keeps only (A′). v1's (1.1) is
introduced as a "universal quasi-limiting distribution" without the
clause on exponential uniform convergence that v2 adds. v1 numbers the
c_2(α) formula (2.4) where v2 has (2.4) for the two-sided bound on
sup_ρ P_ρ(t < τ_∂) and (2.5) for c_2(α). Assumption (A), (A1), (A2),
Theorem 1.1 and conditions (i)–(vi) read identically in both versions.
The published version's text was not compared.

**Hooks.** Both consumers are research pages and both name the
conditions by their labels.
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/_index|survivor_qsd_diffusive_repose]]
poses as its bridge obligation "the centered-multiplier block-Doeblin
lemma powering the Champagnat-Villemonais (A1)/(A2) import — uniform
QSD convergence at horizon C (log p)^2", an intended application of
Theorem 2.1 whose hypotheses it has not established, and records the
citation as "verified at statement level" for "PTRF 164 (2016) and EJP
28 (2023)" (the second is a different paper of the same authors, not
carded);
[[research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
describes the route as reducing "conditioned ergodicity to a
minorization (A1) and survival-comparability (A2), both finite checks
at fixed (V, k) on the certificate's own matrix". The labels and the
shape of (A1) (a Doeblin-type minorization of the conditioned
one-step law) and (A2) (comparison of survival probabilities) match
the print. Two readings are the consumers': the paper's process runs in
continuous time t ≥ 0, and the consumers' objects are discrete-time
chains (the paper's Section 4 treats discrete state spaces in
continuous time, and no discrete-time restatement was found in the
pages read); and (A2) is a condition for all t ≥ 0, so calling it a
"finite check" at a fixed horizon is the consumer's claim about its
own finite matrices, not the print's. On the shelves the card sits on
[[library/probability|the probability shelf]].

**Read status: claims checked.** The setting, Assumption (A) with (A1)
and (A2), Theorem 1.1 (page 2), Assumptions (A′) and (A″) and Theorem
2.1 with Corollary 2.2 and Remark 1 (pages 6–7) were read clause by
clause on the page images of arXiv v2; the same statements were read on
v1's pages 2 and 6–7 for comparison; Proposition 1.2, Theorem 1.3 and
§ 2.1's comments were read on the text layer of v2. No proof (Sections
5–6) was read, the applications were not read, and the journal version
was not seen.

## Extracted results

- [[library/champagnat_villemonais_2016/theorem_1_1|Theorem 1.1: Assumption (A) and the explicit uniform exponential bound]].
- [[library/champagnat_villemonais_2016/theorem_2_1|Theorem 2.1: six equivalent conditions for uniform QSD convergence]].
