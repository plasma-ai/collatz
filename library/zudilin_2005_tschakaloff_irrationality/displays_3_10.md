---
name: zudilin_2005_tschakaloff_irrationality/displays_3_10
title: "Displays (3)–(10): the integer forms B_n T_q(z) − A_n"
desc: |
  Displays (3)-(10) (pages 2-3): the polynomial R_n(T; q) with integer
  coefficients C_k(q) of degree at most n(n+1)/2, the series I_n with
  shift m = floor(beta n), its expansion (8), and the clearing (9) that
  makes I~_n = B_n T_q(z) - A_n with A_n, B_n integers.
tags: []
sources: []
created: 2026-09-09T15:29:19Z
updated: 2026-10-05T06:03:24Z
---

# Displays (3)–(10): the integer forms B_n T_q(z) − A_n

[[zudilin_2005_tschakaloff_irrationality/_index|Source digest]]

***

## Statement

Section 2, pages 2–3, with q first treated as a variable. For a
positive integer n,

    R(T; q) = R_n(T; q) = (1 − qT)(1 − q²T) ⋯ (1 − q^n T)
            = Σ_{k=0}^{n} C_k(q) T^k,                                (3)

where for k = 0, 1, …, n

    C_k(q) = C_{k,n}(q) ∈ Z[q]                                        (4)

is a polynomial in q with

    degree C_k(q) ≤ n(n + 1)/2.                                       (5)

Hence, if q = q_1/q_2, then

    q_2^{n(n+1)/2} C_k(q_1/q_2) ∈ Z                                   (6)

for k = 0, 1, …, n and arbitrary non-zero integers q_1 and q_2. Let
m = ⌊βn⌋, where β = (√5 − 1)/2 is the positive root of x² + x − 1, and

    I_n = I_n(z; q)
        = Σ_{t=1}^{∞} R_n(q^{−t}; q) z^{t+m} q^{−(t+m)(t+m−1)/2},        (7)

convergent for |q| > 1. Using (3),

    I_n = Σ_{k=0}^{n} z^{−k} C_k(q) q^{k(k−1)/2 + km} · T_q(z)
          − Σ_{k=0}^{n} C_k(q) Σ_{l=0}^{k+m} z^{−(k−l)}
                                    q^{k(k−1)/2 + km − l(l−1)/2}.     (8)

If q = q_1/q_2 and z = z_1/z_2 with q_1, q_2, z_1, z_2 ∈ Z \ {0}, then
by (6) and (8) the quantity

    Ĩ_n = Ĩ_n(z; q)
        = z_1^n z_2^m q_1^{m(m−1)/2} q_2^{n(n+1)/2 + n(n−1)/2 + nm} I_n  (9)

is of the form

    Ĩ_n = B_n · T_q(z) − A_n,                                        (10)

where A_n and B_n are integers, determined by (8) and (9).

Read from the page images of pages 2–3. Two facts the print states
beside the displays and the consumers lean on: equality in (5) holds
only for k = n, which drives the asymptotics (11) of the coefficient
of T_q(z); and R_n(q^{−t}; q) = 0 for t = 1, …, n, so the sum (7)
starts effectively at t = n + 1 and I_n ≠ 0 for all large n (12). The
shift β is fixed at (√5 − 1)/2 in the print; Section 3 says this
choice is optimal for the construction and that β = 0 is Szász's
method. Page 5 gives the closed form
C_k(q) = (−1)^k [n choose k]_q q^{k(k+1)/2}.

## Proof and use

**Read status: claims checked; derivations read, not verified.** The
displays are finite algebra (multiplying out (3), the degree count (5),
the rearrangement of the double sum in (8)) and were read on the page
images; they are not independently re-derived here. The consumers'
2-adic size estimates are theirs.

[[../math/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|qdiff_tschakaloff_transposition]]
takes (3), (8), (9) at z = 1 with a variable shift m = ⌊βn⌋ and
measures Ĩ_n 2-adically;
[[../math/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|the
ramp lead's derivation]] imports (3)–(10) as its only borrowed
construction and reproves the place-specific estimates, and its
[[../math/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/audit|audit]]
records that a tail bound by twice the first summand need not hold
(q = 9/4) and that the derivation bounds the tail by twice the raw
leading scale instead — a caution for anyone turning the print's
asymptotic equivalence (12) into an inequality;
[[../math/research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
takes (7)–(10) at zero shift as the classical Tschakaloff–Szász Padé
pair. Cautions: the clearing exponent in (9) is written for the
Archimedean argument, and a consumer changing the shift or the place
must re-derive integrality from (6) and (8), as the transposition lead
does; (10) determines A_n and B_n only through (8) and (9), so the
print gives no closed form for them.
