---
name: library/vaananen_wallisser_1989_tschakaloff_independence/satz
title: "SATZ: the p-adic and Archimedean linear independence measure"
desc: |
  The SATZ (pages 200-201): for q = r/s, |r| > 1, and points alpha_i
  with no ratio a power of q, a p-adic or Archimedean linear
  independence measure under the window
  gamma = delta(p) + log|s|_p / log h < Gamma(l, sigma). Hypotheses
  read on page 200; the page-201 conclusion is held, not checked here:
  consumers record it at sigma = 0 for f(0) and the f(alpha_i); its
  extension to the derivatives f^{(s)}(alpha_i), s <= sigma, is this
  card's unverified reading of the abstract and Skolem's statement.
tags: []
sources: []
created: 2026-09-09T15:29:19Z
updated: 2026-09-09T15:42:08Z
---

# SATZ: the p-adic and Archimedean linear independence measure

[[library/vaananen_wallisser_1989_tschakaloff_independence/_index|Source digest]]

## Statement

The function is f(x) = Σ_{n≥0} q^{−binom(n+1, 2)} x^n, display (1) on
page 199, the solution of f(qx) = xf(x) + 1 (abstract). |·| = |·|_∞ is
the Archimedean absolute value on R and |·|_p the p-adic absolute value
on Q_p normalized by |p|_p = 1/p (page 200).

**SATZ** (page 200, hypothesis clauses as printed; translated). Let l,
σ be nonnegative integers, q = r/s ∈ Q, (r, s) = 1, |r| > 1, s ≥ 1,
h = h(q) = max{|r|, s}. Let α_i, i = 1, …, l, be nonzero rational
numbers with α_i/α_j ≠ q^n for all n ∈ Z and i ≠ j. Let p be prime or
p = ∞ and

    (2)  γ := δ(p) + (log |s|_p)/(log h) < Γ = Γ(l, σ)
            = (2l(σ + 1) + 1 − √(1 + 4l²(σ + 1)²)) / (2l(σ + 1)).

The statement continues on page 201 (PDF page 4 of the held scan),
located there when the file was filed and not checked clause by clause
here. By the consumers' record
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]], page-image check at σ = 0;
[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]):
δ(p) = 1 for p prime, and the conclusion is a linear independence
measure |L|_p > Λ · H^{−δ(p) − θ − ε} for integer linear forms L in
the values — recorded at σ = 0 for f(0) = 1 and the f(α_i) — with
θ = θ(l, σ, γ) = (2l(σ + 1) − 1 + √(1 + 4l²(σ + 1)²)) /
(2 − γ(2l(σ + 1) + 1 + √(1 + 4l²(σ + 1)²))) and an effective Λ. That
the values at general σ are f(0) and f^{(s)}(α_i), i ≤ l, s ≤ σ, in
Q_p (or R for p = ∞), is this card's reading of the abstract ("values
of f and its derivatives … both in the archimedian and p-adic case"),
Skolem's statement on page 199 and the parameter σ, not a consumer's
record. None of these clauses is checked on this card.

Values of the window evaluated from (2): Γ(1, 0) = (3 − √5)/2 and
Γ(2, 0) = (5 − √17)/4, the two instances the corpus uses. The formula
for Γ(l, 0) is the reciprocal of Rochev's M = l + 1/2 + √(l² + 1/4)
([[library/rochev_2010_q_hypergeometric_measures/theorem_1|the 2010
arXiv note's Theorem 1]] at d = 1), the identity
[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
uses.

## Proof and use

**Read status: unread (hypotheses checked on page 200 only); proof not
read.** The proof occupies pages 201–212 of the held scan; nothing
past page 200 was checked here.

The corpus uses the SATZ at σ = 0 (values only) and p = 2 with
q = 3^c/2^{c+h} on the divergence corridor 3^c > 2^{c+h}, so h(q) = 3^c,
|s|_2 = 2^{−(c+h)} and, granting δ(2) = 1,
γ = 1 − (c + h) log 2 / (c log 3): the constant-gap family at l = 1
(γ = 1 − log 2/log 3 < Γ(1, 0)) and THEOREM R1(b) at l = 2
(γ < Γ(2, 0) iff h/c > θ*) on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]]; the ℓ = 3 and ℓ = 4 quasi-affine families of
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|L602's derivation package]]
with the same γ read as a divergence-rate ceiling. Cautions for
consumers: the hypothesis on the points forbids α_i/α_j ∈ q^Z for
every integer exponent, zero included, so the points must be distinct;
|r| > 1 is required but s ≥ 1 is not bounded, so h(q) switches from |r|
to s off the corridor and γ changes form there; and the printed
theorem is stated for p prime or ∞ with rational q and rational points,
so nothing here covers algebraic q or points.
