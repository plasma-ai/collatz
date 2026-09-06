---
name: library/mazur_2026_positive_density_log_time/lemma_7_3
title: 'Lemma 7.3: the full valuation history gives the 10.46 time bound'
desc: |
  For the source's central and terminal restricted histories, all odd steps
  and all divisions by two, including the final seed-to-1 step, total at most
  (523/50) log x ordinary steps.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Section 7, Lemma 7.3.
created: 2026-09-06T22:00:00Z
updated: 2026-09-06T22:00:00Z
---

# Lemma 7.3: the full valuation history gives the 10.46 time bound

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

## Statement and scope

Take `b0 = 512^5` and the selected source histories constructed in Sections
3-6 of the version 2 paper: every earlier block is central and the terminal
block retains restriction (5.2), as described in
[[library/mazur_2026_positive_density_log_time/proposition_5_3|Proposition 5.3]].
The root `M` has `S(M) = 1`. Lemma 7.3 states that every such source `x`
satisfies

    tau(x) <= (523/50) log x.

Here `tau` counts the ordinary map's odd `3x+1` steps and individual
divisions by two, and `log` is natural, exactly as in
[[library/mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]].
This conclusion concerns the selected histories, not every inverse history
of `M` or every integer. Section 8 retains the estimate when the initial
floor is enlarged to `2^80` and the overshoot caps are enlarged: its argument
uses the central depth restriction and lower barriers, rather than the
smaller cap.

## Time conversion and reading status

**Read status: claims checked; proof not independently verified here.** The
scope and constants were checked in Section 7, pages 8-10, and the final
assembly on page 13 of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).

Write `d` for the Syracuse depth from `x` to `M` and `D = d+1` for its
depth all the way to 1. Let `A_all` sum **all** valuations, including
`v2(3M+1)`. Then `T^(D+A_all)(x) = 1`. Lemma 7.2 bounds

    D <= kappa log x,    kappa = 34881/10000.

The source checks that every odd value before the final 1 is at least 4096,
including intermediate values inside blocks. With
`L = log 2` and `h = log(12289/4096)`, telescoping the complete orbit gives

    (D+A_all) L <= D(L+h) + log x.

The rationally bounded logarithmic comparison

    kappa(L+h) + 1 <= (523/50) L

then converts the odd-depth estimate to ordinary time. Omitting the final
valuation at the seed would fail to establish the stated total stopping-time
bound. The proof uses deterministic restrictions on these histories, not a
presumption that their actual valuations are independent geometric variables.
