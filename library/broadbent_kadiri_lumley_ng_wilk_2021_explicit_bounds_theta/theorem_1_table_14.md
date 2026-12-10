---
name: broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14
title: "Theorem 1 and Table 14: explicit lower bound for theta(x) above e^20"
desc: |
  Theorem 1 (p. 2) and Table 14 (p. 31, k = 0, log X_0 = 20): explicit lower
  bound theta(x) >= (1 - 9.1639 * 10^(-5)) x for all x > e^20. Claims checked
  on arXiv:2002.11068v2; proof not verified here.
tags: []
sources:
  - "Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), no. 331, 2281-2315 (arXiv:2002.11068v2), Theorem 1 (p. 2) and Table 14 (p. 31)."
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# Theorem 1 and Table 14: explicit lower bound for theta(x) above e^20

[[broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/_index|Source digest]]

***

## Statement

Broadbent–Kadiri–Lumley–Ng–Wilk (2021), Theorem 1 (arXiv:2002.11068v2,
p. 2, eq. (1.1)), states for $k = 0$ and any $X_0 \ge e^{20}$ that

$$
\vartheta(x) \ge (1 - m_0) x \qquad \text{for all } x \ge X_0,
$$

with $m_0 = \varepsilon(\ln X_0) + 1.03883(X_0^{-1/2} + X_0^{-2/3} + X_0^{-4/5})$.
Table 14 (Appendix B.5.1, p. 31, stated with strict inequality
$(1 - m_0) x < \vartheta(x) < (1 + M_0) x$ for all $x > X_0 = X_1$) gives at
$\ln X_0 = 20$ the entry $m_0 = 9.1639 \times 10^{-5}$, yielding for every
real $x > e^{20}$

$$
\vartheta(x) \ge \left(1 - 9.1639 \times 10^{-5}\right) x
= \left(1 - \frac{91639}{10^9}\right) x.
$$

## Proof and read status

**Read status: claims checked; proof not verified.** Theorem 1 (p. 2) and the
$\ln X_0 = 20$ row of Table 14 (p. 31) were checked directly on
arXiv:2002.11068v2. The proof in Section 3.6–3.7 and the Appendix B
computations are not verified here.

## Corpus use

Supplies the high-scale lower bound $\vartheta(u N) \ge (1 - 91639/10^9) u N$
on Kummer prime cells whose upper endpoint obeys $u N_0 > e^{20}$ in
[[../wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767]],
Clause `(c)` (Chebyshev Triple A). It is load-bearing on $96$ of the $182$
Padé rate rows behind the arbitrary-orbit growth rate $\mu = 1.4409$ and the
simultaneous `W1`–`W4` linear floors; it is not used in `L13767(b)` or in
[[../wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]].
