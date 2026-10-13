---
name: evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5
title: "§5: an S-unit equation in more than two unknowns with many solutions"
desc: |
  For K = Q and every sufficiently large s there are a set S of s places and
  infinitely many pairwise S-inequivalent (n + 1)-tuples for which
  α_1 x_1 + ... + α_n x_n = α_{n+1} (n > 2) has at least
  exp((4 + o(1))(s/log s)^{1/2}) non-degenerate S-unit solutions (pages 464,
  476): no bound independent of the group holds outside finitely many
  classes.
tags: []
sources: []
created: 2026-09-09T17:57:39Z
updated: 2026-10-07T19:27:54Z
---

# §5: an S-unit equation in more than two unknowns with many solutions

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Source digest]]

***

## Statement

Setting (page 464): the equation

    (7)  α_1 x_1 + ... + α_n x_n = α_{n+1}   in x_1, ..., x_n ∈ U_S,

with (α_1, ..., α_{n+1}) ∈ (K*)^{n+1} and n > 2. If U_S is infinite, an
equation of this type may have infinitely many solutions for which some
non-empty proper subsum of α_1 x_1 + ... + α_n x_n vanishes; such solutions
are called degenerate. S-equivalence of (n + 1)-tuples is the analog of
(2).

The result (page 464, proved in §5 on page 476): for K = Q and for any
sufficiently large integer s there is a set S of cardinality s and
infinitely many S-inequivalent (n + 1)-tuples (α_1, ..., α_{n+1}) ∈
(Q*)^{n+1} for which the number of non-degenerate solutions of (7) is at
least exp((4 + o(1))(s/log s)^{1/2}) as s → ∞. "Thus the constant two in
Theorem 1 and the number s + 1 in Theorem 2 must be replaced by a number at
least as large as exp((4 + o(1))(s/log s)^{1/2}) as s → ∞." The print
leaves the parenthesis after exp unclosed in that sentence; the quotation
closes it. Page 464 sets against this the Evertse–Győry result that, apart
from finitely many S-inequivalent tuples, the solutions of (7) lie in at
most 2^{(n+1)!} proper linear subspaces of K^n.

## Proof and use

**Read status: claims checked; construction read, not verified.** Page
464 and §5 (page 476) were read on the page images. The construction: by
Theorem 3 of the Erdős–Stewart–Tijdeman paper (reference [2], printed
"to appear"; Theorem 3 sits on page 49 of the print carded on
[[erdos_stewart_tijdeman_1988_many_solutions/_index|that card]], whose
extracted Theorem 4 page carries a different count), for s large there are
a set W of s − 1 prime numbers and a positive integer c such that
x_1 − x_2 = c has at least exp((4 + o(1))(s/log s)^{1/2}) solutions in
positive integers with all prime factors from W; S consists of the infinite
place and the places of W; primes q_1 < q_2 < ... are chosen larger than
every prime of W and than c + n − 3, with q_{i+1} > q_i + c + n − 3; for
each j the S-unit equation
x_1 − x_2 + q_j x_3 + x_4 + ... + x_n = c + q_j + n − 3 has at least that
many solutions (x_3 = ... = x_n = 1), at most 2n of them degenerate; and the
tuples (1, −1, q_k, 1, ..., 1, c + q_k + n − 3) are pairwise S-inequivalent
by the q_k-adic value of (43).

In the corpus
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's uniform-count
import row]] records this statement, under the name
Győry–Stewart–Tijdeman–Evertse and in the form carried by Evertse 2004
(exp(2 r^{1/2}(log r)^{−1/2}) for a rank-r subgroup of (Q^×)^n, infinitely
many Γ-equivalence classes), as the fence showing that for n ≥ 3 no bound
independent of the group holds outside finitely many coefficient classes;
the print's constant is 4 + o(1) with s = |S|. The print names no subgroup
of (Q^×)^n and says only that U_S has rank s − 1 (page 467), while its
solutions (x_1, x_2, 1, ..., 1) lie in U_S × U_S × {1}^{n−2}, of rank
2(s − 1); under this card's reading r = 2(s − 1), not the print's, the
constant becomes 2√2 + o(1) in r and the carried form is weaker and
implied. The
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] records that the example does not contact L611's import, which works
at one fixed group with the endpoint data in the coefficients, and describes
the construction's anatomy (a two-term subequation padded with fixed
coordinates and a moving prime coefficient). Cautions: the statement is
about the supremum over coefficient tuples and over the sets S of a given
cardinality; at a fixed group and fixed n the coefficient-uniform counts of
the Evertse–Győry and Evertse–Schlickewei–Schmidt papers stand, and this
example shows only that their dependence on the group cannot be dropped.
