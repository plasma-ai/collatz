---
name: vaananen_wallisser_1991_jnt/theorem_1
title: "Theorem 1: the D-point p-adic measure, as the records carry it"
desc: |
  Theorem 1 as the corpus records it (read clause by clause on page 226
  of the print read; both records agree; proof unread): for rational q with
  |q|_p < 1 and points gamma_1, ..., gamma_D in Q* with no ratio a power
  of q, a linear independence measure over Q for f(gamma_1), ...,
  f(gamma_D) under 1 + log|q|_p / log H(q) < (2D + 1 - sqrt(1 + 4D^2))/(2D);
  at D = 1 the ramp lead transcribes |H_0 + H_1 f(gamma_1)|_p >
  C H^{-theta-eps} with theta = 1 + (1 + sqrt 5)/(2 - gamma(3 + sqrt 5)).
tags: []
sources: []
created: 2026-09-09T18:08:31Z
updated: 2026-10-07T19:44:52Z
---

# Theorem 1: the D-point p-adic measure, as the records carry it

[[vaananen_wallisser_1991_jnt/_index|Source digest]]

***

## Statement

The print is described on the source card, whose digest states Theorem 1 as
printed on page 226 and records the clause-by-clause comparison: both
records below agree with the print, the review's once |q|_p = |s|_p and
H(q) = max{|s|, r} are granted under the print's conventions, the ramp
lead's with the print's H = max{|H_0|, |H_1|} supplied. This page keeps
the two records as the consumers carry them.

The zbMATH review (Zbl 0747.11030, Patrice Philippon), for general D:
f(z) = Σ_{n≥0} q^{n(n−1)/2} z^n with q ∈ Q and |q|_p < 1; for
γ_1, …, γ_D ∈ Q* with γ_i/γ_j ≠ q^n for all i ≠ j and n ∈ Z, and

    1 + (log |q|_p)/(log H(q)) < (2D + 1 − (1 + 4D²)^{1/2}) / (2D),

H(q) the usual height of q, the paper gives a linear independence
measure over Q for f(γ_1), …, f(γ_D). The review states no exponent.

The ramp lead's transcription at D = 1: q = s/r ∈ Q with (s, r) = 1,
r > 0, |s| > 1 and p | s; f(z) = Σ_{n≥0} q^{n(n−1)/2} z^n; any
γ_1 ∈ Q^×; if

    γ = 1 + log|s|_p / log max{|s|, r} < Γ(1) = (3 − √5)/2,

then for every (H_0, H_1) ∈ Z² \ {0} and every ε > 0,

    |H_0 + H_1 f(γ_1)|_p > C(q, p, γ_1, ε) · H^{−θ−ε},
    θ = 1 + (1 + √5)/(2 − γ(3 + √5)),

with H left undefined in the transcription. With p | s and (s, r) = 1,
log|s|_p = log|q|_p and max{|s|, r} = H(q), so the two windows agree at
D = 1.

## Proof and use

**Read status: claims checked; proof not read.** Theorem 1 was read
clause by clause on page 226 of the print read, on the source card; the
proof (Sections 3–6, pages 227–235) is unread there. The review names
the method: Padé approximants of the second kind of the system
(f(γ_1 z), …, f(γ_D z)) determined by T. Stihl; the print takes them
from Stihl's Satz 4 (page 227). The ramp lead records that the constants
are per γ_1 (no printed depth uniformity), that Stihl's Hilfssatz 4
(Math. Ann. 268 (1984)) is used verbatim and that the effective
γ_1-dependence enters polynomially through a 3-power denominator; the
source card locates the per-γ_j dependence in the printed statement, the
Hilfssatz 4 citation on page 229 and the denominator factor in Lemma 2
on page 229, and leaves the effectivity and the polynomial dependence
unchecked as proof-level claims.

The consumers instantiate the D = 1 form on the theta ladder at (3, 2):
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
at (s, r, p) = (2, 3, 2) with γ = 1 − log 2/log 3 (certified below Γ(1)
by 3^89 < 2^144 and 199² < 5·89²) and θ ≈ 48.93, and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
at q = 128/243 with γ = 1 − 7/(5 log₂ 3) (certified by 3^4 < 2^9 and
101² > 5·45²), both as prior art beside their own Padé constructions;
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
names the D-point form beside the 1989 SATZ. Cautions carried by the
records: the window depends on q only, so one check covers every
evaluation point; Γ(2) = (5 − √17)/4 lies below the pair's γ, so no
D ≥ 2 instance exists at (3, 2), Γ(2) being the print's Γ(D) at D = 2;
and the exponent as transcribed is 1 + θ(1, 0, γ) in the 1989 SATZ's
notation δ(p) + θ, which is what the vw_measure_dividend route's
surcharge question asks — read on the print, whose θ(γ, D) is
1 + θ(D, 0, γ) for every D (source card digest).
