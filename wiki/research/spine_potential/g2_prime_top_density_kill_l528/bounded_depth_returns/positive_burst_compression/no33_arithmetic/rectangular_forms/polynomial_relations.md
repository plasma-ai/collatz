---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/polynomial_relations
title: "Polynomial relations and the remaining lattice-height problem"
desc: "Specialized relations span in the retained tests but their complete coefficient heights and index cores need a uniform bound."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-28T01:39:26Z
---

# Polynomial relations and the remaining lattice-height problem

***

Use the notation and exact paid bounds of the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|rectangular construction]].

## The next construction and what its first tests show

Raw Hermite transformations give saturated kernels but not a paid norm bound:
at $n=4$ the center-defect, Thue--Morse and fixed binary sample produce raw
coefficient heights of $1310,884,712$ bits. Reduced bases are small on the
same inputs. A proof needs uniform control of that reduction or a different
explicit short-family construction.

One tested construction replaces $q$ by an indeterminate $Y$ and seeks
polynomial relations $R_k(Y)$ of degree at most $2n^2$ among the row monomials
$Y^{e_{ik}-\min_k e_{ik}}$. Expanding by powers of $Y$ gives a matrix with
entries zero or one. Rational nullspace vectors are made integral and divided
by their full integer coefficient content. Specialization at $8/9$ uses the
complete denominator $9^{2n^2}$, then divides the full evaluated coordinate
gcd. This preserves the local equations. Low polynomial degree alone gives
no bound on the integer coefficients of these relations.

The center-defect, Thue--Morse and fixed binary samples at $n=3,4,5,6,8$
all produce spanning specialized families. Their maximum polynomial coefficient
bit lengths grow from $2,8,9$ at $n=3$ to $96,92,93$ at $n=6$, and
$402,312,327$ at $n=8$. At $n=8$ the selected specialized families have
coefficient bit lengths $711,619,647$, with conservative complete margins
$93,185,157$ bits. They miss the convenient repaired norm bound but still
have positive actual margin.

Taking all specialized relations before lattice reduction is a tested repair
of selection-induced index loss. In the center-defect cases:

| n | Selected-family index bits | Its core bits away from 2,3 | All-relations primitive family height bits | Its complete margin | Its index bits | Its core bits |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 895 | 483 | 181 | 276 | 430 | 399 |
| 8 | 4507 | 3020 | 543 | 260 | 2964 | 2951 |

Here the final family is obtained by reducing the integer span of all
relations and then making each returned row primitive. Its index is measured
against the full saturated local kernel *after* that primitive division.
Individual primitive rows need not generate the whole kernel. The remaining
index cores are reported in full; they are neither assumed smooth nor dropped
from a height argument. Index one is not necessary for the spanning consumer.

The next input is a uniform bound on the last required independent vectors,
or on one vector in CONE, exploiting this specific matrix. A promising next
test is to quantify how saturation changes the last independent vector's
height while tracking the entire index core, and then seek an analytic
bound for that operation. The finite comparison with the complete saturated
kernel already passes; an asymptotic bound remains open. This replaces an
unproved square-cofactor cost heuristic with an exact selection problem.

## Degree filtration and the paired repair

[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|The Toeplitz degree argument]] gives one integral relation of degree
at most $n^2$ and coefficient height at most $(2n+1)^7$. Its filtered
specialization identity is exact. [[theory/models_computation/burst_compression/L4477_degree_square_full_span/_index|Degree-$n^2$ full spanning is false]]
at the local word $001000000$, yet that same degree gives pair rank two.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|unit-elimination and paired-family construction]]
tests saturation before specialization, pays the entire coefficient and
original denominator, and isolates the remaining uniform residual-height
bound. [[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|The alternative cofinal paired supplier]] uses $M=18n$
and requires only the two evaluated directions its consumer needs. No
cofinal supplier is proved.
