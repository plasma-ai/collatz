---
name: shaik_2026_positive_density_every_rate/proposition_11_4
title: 'Proposition 11.4: comparison with Mazur''s printed density constant'
desc: |
  The baseline root score exceeds 1/M and the density formulas exceed Mazur's
  printed constant by the factors 22208/825 and 44416/825, about 53.8; the
  mixing coefficient's triple base-2 logarithm is below 176, against Mazur's
  above 2^172.
tags: []
sources:
- Idris Ali Shaik, Positive density of Collatz convergence at every rate above
  3/log(4/3), Hexagon preprint hexagon:2610.00523, version 1, Section 11,
  Proposition 11.4, (Q.mazrecipe), (Q.mazsymbolic) and
  (E.coefficientcomparison).
created: 2026-11-02T19:52:09Z
updated: 2026-11-10T20:04:41Z
---

# Proposition 11.4: comparison with Mazur's printed density constant

[[shaik_2026_positive_density_every_rate/_index|Source digest]]

***

## Statement

Write L3(x) = log2 log2 log2 x. The paper's primitive Fourier coefficient
satisfies L3(C_primitive) < 176, while the coefficient of
[[mazur_2026_positive_density_log_time/section_8|Mazur's Section 8 recipe]]
satisfies L3(C^Maz_primitive) > 2^172 (page 61, from
(E.coefficientcomparison)). Expanding Mazur's recipe as printed, with his root
parameters, gives his density constant c_Maz = 3/(256 M 2^(m_Maz)) of
(Q.mazrecipe). Proposition 11.4 states that the paper's baseline root score
W_* satisfies W_* > 1/M, and that its two baseline density formulas satisfy

    c_MV(W_*) > (22208/825) c_Maz,    c_FM(W_*) > (44416/825) c_Maz

(page 61). The paper reads the second bound, on c_* = c_FM(W_*), as a
conservative factor of about 53.8376 over the printed constant, and as a factor
of about 26.9188 over the benchmark obtained by doubling that constant through
dyadic closure (page 62). The first bound gives c_MV(W_*) a factor of 22208/825
over the printed constant itself.

## Scope

The comparison is conservative by construction: it evaluates the paper's
formulas at Mazur's coarse level m_Maz rather than at the paper's own
optimum, so it bounds the improvement from below and does not give the size
of c_*. A symbolic form, (Q.mazsymbolic), keeps the score and gives a
stronger comparison. The paper evaluates neither c_* nor a final cutoff in
closed form. Appendix B of the paper proves that a smaller analytic
coefficient strictly improves the baseline density formula. The
coefficient-size estimate and this comparison are paper proofs, outside the
Lean release (page 98). Claims checked against the print; proof not verified
here.

## Corpus use

[[lau_2026_explicit_positive_lower_density/appendix_b|Lau's Appendix B]]
bounds Mazur's constants from the other side, as a tower of seven 2s topped
by 173, and [[lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's
Corollary 1.2]] gives an explicit constant at Mazur's clock; this
proposition does not compare the two papers' constants. No corpus page
consumes it.
