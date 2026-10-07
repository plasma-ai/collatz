---
name: gouillon_2006_two_logarithms/corollary_2_3
title: "Corollary 2.3: the two-logarithm lower bound for real positive pairs"
desc: |
  For multiplicatively independent real algebraic alpha_1, alpha_2 > 0 and
  non-zero integers b_1, b_2, log|b_1 log alpha_1 - b_2 log alpha_2| >= -7200
  (3.409 + 1.705/D + 0.946 log D) D^4 h log A_1 log A_2, with the printed h,
  b and A_i.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-10-07T19:28:52Z
---

# Corollary 2.3: the two-logarithm lower bound for real positive pairs

[[gouillon_2006_two_logarithms/_index|Source digest]]

***

## Statement

Setting (Section 2, pages 126–127): α_1 and α_2 are non-zero complex
algebraic numbers, log α_1 and log α_2 any non-zero determinations of
their logarithms, b_1 and b_2 non-zero rational integers, and

    Λ = b_1 log α_1 − b_2 log α_2.

h(α) is the absolute logarithmic height,
h(α) = (1/d)(log|a| + Σ_{i=1}^{d} log max(1, |α^{(i)}|)) for the minimal
polynomial a ∏_{i=1}^{d}(X − α^{(i)}) of α over Z, and
D = [Q(α_1, α_2) : Q]/[R(α_1, α_2) : R]. For the corollaries α_1 and α_2
are multiplicatively independent, and

    b = b_1/(D log A_2) + b_2/(D log A_1),

with A_1, A_2 real numbers > 1 such that

    log A_i ≥ max{h(α_i), |log α_i|/D, 1/D}   (i = 1, 2).

Corollary 2.3 (page 128), whose "moreover" adds to the multiplicative
independence of Corollary 2.2: Suppose moreover that α_1 and α_2 are real
numbers > 0. Then

    log|Λ| ≥ −7200 (3.409 + 1.705/D + 0.946 log D) D⁴ h log A_1 log A_2,

with

    h = max{log b + 3.1, 1000/D, 512 + 256/D + 142 log D}.

The remarks on page 128: the constant 1000 in h is arbitrary and the
other constants depend on that choice; the multiplicative constant
decreases in b and tends to about 6800; compared with Corollaries 1
and 2 of Laurent–Mignotte–Nesterenko [5], against which the print sets
Corollaries 2.2 and 2.3 together, the bound is more efficient only if
approximately log b ≥ 3000 log(eD).

Sign convention for b, disclosed. Section 2 (page 126) sets
Λ = b_1 log α_1 − b_2 log α_2 "with b_1 and b_2 two nonzero relative
integers", so the coefficients are signed; the corollary preamble
(page 127) then says "We put" b = b_1/(D log A_2) + b_2/(D log A_1), and
Corollaries 2.2–2.3 (page 128) use log b inside h with no positivity or
absolute-value convention stated for b, so log b is defined only when
b > 0. This card records the statement as printed and applies no sign
normalization of its own. The corpus's (2, 3) application has
b_1, b_2 > 0, where b > 0 and log b is defined.

## Proof and use

**Read status: claims checked; proof not verified.** The statement, its
preamble and Corollary 2.2 were read on the page images of pages 127–128
(PDF pages 4–5). The proof (Section 5, page 144: "The proof of Corollary
2.3 is similar", after Corollary 2.2's parameter choice) was located in
the text layer and not read.

At (α_1, α_2) = (2, 3): D = 1, h(2) = log 2 and h(3) = log 3, so the
least admissible choices are log A_1 = 1 (the 1/D term) and
log A_2 = log 3; b = b_1/log 3 + b_2; D⁴ = 1 and log D = 0, so the bound
reads log|b_1 log 2 − b_2 log 3| ≥ −7200 × 5.114 × log 3 × h with
h = max{log b + 3.1, 1000}, the third entry being 768. This is the
reading of
[[../wiki/research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure/_index|L413's
two_log_second_measure lead]], which uses it as a constant floor
exp(−c_0), c_0 ≈ 4.05 × 10⁷, while log b + 3.1 ≤ 1000, and as
|Λ| ≥ (e^{3.1} b)^{−c} with c ≈ 4.05 × 10⁴ beyond; the lead writes the
range in terms of the coefficient q where the print has
b = b_1/log 3 + b_2, about 2.44 q when |Λ| is small (b_1 ≈ q log 3/log 2),
so the constant range ends near q = e^996 rather than the lead's e^997,
while the lead's crossover q0 ≈ 4 × 10⁷, inside that range, does not
move. Cautions: the bound needs b_1, b_2 both non-zero,
multiplicative independence (true for 2 and 3), and log A_i at least
1/D, which at α = 2 exceeds h(2); the lead's certified specialization
with a computed crossover is its recorded upgrade and does not yet exist.
