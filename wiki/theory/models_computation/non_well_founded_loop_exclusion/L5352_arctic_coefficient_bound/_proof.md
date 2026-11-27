---
name: theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/_proof
desc: "Finite-word weight bounds and the exact trajectory from 63728127."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T17:58:03Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/_proof

Let ell(n)=floor(log2 n), the number of binary digits below the leading 1.
Every finite contributing path in the max-plus evaluation of g(n) uses
at most ell(n)+2 coefficients: one initial coefficient, at most ell(n)
digit coefficients, and one output coefficient. A path starting at an
affine constant uses fewer. Thus

    g(n)<=(ell(n)+2)B.

The finite value g(1) is either an output constant or a maximum of sums
of an initial and an output coefficient, so g(1)>=-2B. Therefore

    g(n)-g(1)<=(ell(n)+4)B.                               (1)

If the actual positive integer trajectory from n reaches 1 using e even
steps and o odd steps, summing the assumed margins gives

    e delta_e + o delta_o <= g(n)-g(1).                  (2)

This uses a finite trajectory only; no convergence premise is imposed on
other integers. The local evidence recomputes the trajectory from
63728127 to 1 and checks

    ell(63728127)=25, e=235, o=357.

Equations (1)--(2) give the asserted inequality. With integer coefficients,
all finite g(n) are integers, so a strict comparison has margin at least
1. Taking B to be the maximum absolute value of the finite coefficients
and rounding up gives ceil(592/29)=21, ceil(235/29)=9 and
ceil(357/29)=13 for the three strictness alternatives.

For a universal affine max-plus rule certificate, the finite strict row
comparisons have a positive minimum coefficient gap. Scaling all finite
weights by its reciprocal makes each strict dynamic step have margin at
least 1. The normalized coefficient sizes must obey the same bound.
This does not make arbitrary real coefficients integral and gives no
upper bound on their sizes.

The argument requires the interpretation of each finite positive
numeral and an actual same-integer trajectory to 1. It neither substitutes
2-adic words for these integers nor claims that the controls have no
cycles. Any strict certificate for a control cycle already contradicts
the finite-loop comparison independently of this size bound.
