---
name: theory/models_computation/burst_compression/L9976_paid_partial_point_transversality/_refutation
title: "Paid partial point independence forces original-image transversality \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Paid partial point independence forces original-image transversality — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

There are cofinally paid, primitive, point-independent families of three
rows in the actual zero-word kernel whose **every original pair is zero**.
They rule out promoting the result in L9975 to the existential two-original-direction supplier.

For n>=5 and j=0,1,2, put

    W^(j)_(j+m)=(-1)^m Y^((j+1)(n+1-m)) [n+1 choose m]_Y,
                    0<=m<=n+1,

with other coordinates zero, supported through 2n-1. The Gaussian
identity after the column weights Y^binom(k+1,2) makes W^(j) kill
the rows 0,...,n. Its degree is at most n^2 and each coordinate has
coefficient sum at most 2^(n+1). Define

    R_j=(bS-a)W^(j).

Both W^(j) and SW^(j) kill the original rows. The exact zero-fibre identity
L9966 makes the full original pair of 9^deg(R_j)R_j(q) equal to (0,0).
The three evaluations are independent: their first nonzero coordinates
are j, with nonzero diagonal values -a W^(j)_j(q).

These rows have no hidden evaluated division. Since a,b are coprime and
the Gaussian rows are primitive, the rows are primitive as well: reduction
modulo any prime, or an irreducible polynomial over Q, makes bS-a injective
unless b vanishes, when the nonzero scalar -a is injective. Their coordinate
coefficient sums are at most (a+b)2^(n+1)<=b2^(n+2). Consequently their
complete surplus is at least

    (120-70log2 3)n^2+(74-62log2 3)n+5-5log2 3-log2 5,

which tends to infinity. The same unchanged zero word is used at all
orders. The executable evidence checks n=6,10,16, with strict surplus floors 215,826,2430 and exact pair (0,0) for every row.

This refutes a claim about an arbitrary supplied paid partial family.
It does not refute the existential the existential two-original-direction supplier supplier. In this example division
by bS-a exposes W^(j), but doing that to general rows whose pair happens
to vanish only after q-specialization does not give an integral polynomial
division at controlled height. Numerical divisibility is not a free
polynomial lift.
