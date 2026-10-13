---
name: vaananen_wallisser_1989_tschakaloff_independence/satz
title: "SATZ: the p-adic and Archimedean linear independence measure"
desc: |
  The SATZ (pages 200-201): for q = r/s, |r| > 1, and points alpha_i
  with no ratio a power of q, a p-adic or Archimedean linear
  independence measure |L|_p > Lambda H^(-delta(p)-theta-epsilon) for
  integer linear forms L in f(0) and the derivatives f^(tau)(alpha_j),
  tau <= sigma, under the window
  gamma = delta(p) + log|s|_p / log h < Gamma(l, sigma). Hypotheses
  read on page 200 and the conclusion on page 201 of the scan read,
  clause by clause; proof not read.
tags: []
sources: []
created: 2026-09-09T15:29:19Z
updated: 2026-10-07T19:44:52Z
---

# SATZ: the p-adic and Archimedean linear independence measure

[[vaananen_wallisser_1989_tschakaloff_independence/_index|Source digest]]

***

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

    (2)  γ = δ(p) + (log |s|_p)/(log h) < Γ = Γ(l, σ)
            = (2l(σ + 1) + 1 − √(1 + 4l²(σ + 1)²)) / (2l(σ + 1)).

The statement continues on page 201 (PDF page 4 of the scan read),
read there clause by clause on the page image (translated):

    with δ(∞) = 0 and δ(p) = 1 for p prime. Let

    (3)  L = h_0 f(0) + Σ_{τ=0}^{σ} Σ_{j=1}^{l} h_{τ,j} f^{(τ)}(α_j)

    be a linear form in the values f(0), f^{(τ)}(α_j) with rational
    integer coefficients h_0, h_{τ,j}, not all zero. Then: for every
    ε > 0 there is an effectively computable positive constant
    Λ = Λ(q, p, α_1, …, α_l, l, σ, ε) such that, with

    θ = θ(l, σ, γ) = (2l(σ + 1) − 1 + √(1 + 4l²(σ + 1)²)) /
                     (2 − γ(2l(σ + 1) + 1 + √(1 + 4l²(σ + 1)²)))

    and H = max{|h_0|, |h_{τ,j}|},

    |L|_p > Λ H^{−δ(p) − θ − ε}.

A Bemerkung on page 201 notes that (2) gives |q|_p > 1, so f (display
(1)) converges in Q_p. The consumers' record
([[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]], page-image check at σ = 0;
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]])
— δ(p) = 1 for p prime, the measure |L|_p > Λ · H^{−δ(p) − θ − ε} at
σ = 0 for f(0) = 1 and the f(α_i), and the exponent θ(l, σ, γ) as
displayed — agrees with the print clause by clause. That the values at
general σ are f(0) and f^{(τ)}(α_j), j ≤ l, τ ≤ σ, in Q_p (or R for
p = ∞), is read from (3) itself.

Values of the window evaluated from (2): Γ(1, 0) = (3 − √5)/2 and
Γ(2, 0) = (5 − √17)/4, the two instances the corpus uses. The formula
for Γ(l, 0) is the reciprocal of Rochev's M = l + 1/2 + √(l² + 1/4)
([[rochev_2010_q_hypergeometric_measures/theorem_1|the 2010
arXiv note's Theorem 1]] with P(z) = p_1 z, so d = 1, and
s_1 = … = s_l = 1, so S = l), the identity
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
uses.

## Proof and use

**Read status: claims checked; proof not read.** The hypotheses were
checked on the page image of page 200 and the conclusion, with δ(p),
(3), Λ, θ and H, on the page image of page 201 (PDF page 4 of the scan read). The proof occupies pages 201–212 of the scan read and was not
read.

The corpus uses the SATZ at σ = 0 (values only) and p = 2 with
q = 3^c/2^{c+h} on the divergence corridor 3^c > 2^{c+h}, so h(q) = 3^c,
|s|_2 = 2^{−(c+h)} and, with δ(2) = 1,
γ = 1 − (c + h) log 2 / (c log 3): the constant-gap family at l = 1
(γ = 1 − log 2/log 3 < Γ(1, 0)) and THEOREM R1(b) at l = 2
(γ < Γ(2, 0) iff h/c > θ*) on
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]]; the ℓ = 3 and ℓ = 4 quasi-affine families of
[[../wiki/theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|L602's derivation package]]
with the same γ read as a divergence-rate ceiling. Cautions for
consumers: the hypothesis on the points forbids α_i/α_j ∈ q^Z for
every integer exponent, zero included, so the points must be distinct;
|r| > 1 is required but s ≥ 1 is not bounded, so h(q) switches from |r|
to s off the corridor and γ changes form there; and the printed
theorem is stated for p prime or ∞ with rational q and rational points,
so nothing here covers algebraic q or points.
