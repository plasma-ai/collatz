---
name: lau_2026_explicit_positive_lower_density/appendix_b
title: 'Appendix B: tower bounds for the constants of Mazur''s positive-density theorem'
desc: |
  From the arithmetic definitions of Mazur's Section 8, his density constant
  and cutoff satisfy 1/c_M < D_M and X_M < D_M, D_M a tower of seven 2s topped
  by 173, so his Theorem 1.1 holds with cutoff D_M and density 1/D_M.
tags: []
sources:
- Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon preprint hexagon:2610.00249, version 2, display (1.1) and
  Appendix B.
created: 2026-11-02T19:52:09Z
updated: 2026-11-25T14:39:13Z
---

# Appendix B: tower bounds for the constants of Mazur's positive-density theorem

[[lau_2026_explicit_positive_lower_density/_index|Source digest]]

***

## Statement

Let D_M = 2^2^2^2^2^2^2^173, a tower of seven 2s topped by 173, exponents
grouped from the top. The density constant c_M and the cutoff X_M that
[[mazur_2026_positive_density_log_time/section_8|Mazur's Section 8 recipe]]
defines satisfy 1/c_M < D_M and X_M < D_M. Consequently
[[mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
holds with the cutoff X0 = D_M and the density constant c = 1/D_M
(display (1.1), page 2; proof on pages 69–71).

Section 1 of the paper says that the pair (X0, c) is not explicitly specified
in Mazur's proof. Mazur's Section 8 does define both numbers by a finite
recipe; what the appendix adds is a closed-form bound for them.

## Proof and read status

The appendix works only with the arithmetic definitions; it neither modifies
Mazur's construction nor checks his analytic inputs. It writes
a_M = 2^170 for Mazur's E_*, bounds the iterated polynomial p_M by
3^(r_M) < log2 p_M < 4 a_M 3^(r_M) with r_M = R_* − 1 (display (B.1)),
then bounds his mixing constant C_M, the scale and level parameters, M_M and
m_M (displays (B.2)–(B.3)), and counts iterated logarithms: for Y = 1/c_M
and Y = X_M, the sixth iterated base-2 logarithm is below 2^172 + 17 and the
seventh below 173 (Section B.3, page 71). Its transcriptions of Mazur's
quantities agree with the recipe recorded on
[[mazur_2026_positive_density_log_time/section_8|Mazur's Section 8 page]]
(A_*, E_*, T_*, R_*, g, C, b, F, N, N_t and c). Claims checked against the
print; the inequalities were read, not recomputed.

## Scope

The appendix bounds Mazur's constants from one side: it states that his
theorem survives with the larger cutoff and the smaller density constant. The
same displays also bound c_M from above, which the appendix does not state:
c_M < 1/M_M and (B.2)–(B.3) give log2 M_M > 3^(r_M), with
r_M > 2^(2^172). If those displays are right, Mazur's constant is far below
the 1/D_A of
[[lau_2026_explicit_positive_lower_density/corollary_1_2|Corollary 1.2]],
whose D_A is a tower of three 2s topped by 163.

## Corpus use

[[mazur_2026_positive_density_log_time/_index|Mazur's source card]] calls his
constants explicit but not practically evaluable; this page records their
size.
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
keeps Mazur's recipe for c and X0, so the same bounds apply to the corpus
statement; no corpus page consumes them.
