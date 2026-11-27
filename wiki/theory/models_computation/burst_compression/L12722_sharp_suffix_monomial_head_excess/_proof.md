---
name: theory/models_computation/burst_compression/L12722_sharp_suffix_monomial_head_excess/_proof
title: "The sharp monomial-head excess for a suffix of ones \u2014 argument"
desc: "An all-degree obstruction to minimal heads has an explicit paid repair with actual head order."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# The sharp monomial-head excess for a suffix of ones — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

At Y=-1, scale rows and columns of the zero-word matrix by their
nonzero signs. Its columns alternate between the constant vector and
the vector ((-1)^i)_(i=1)^n. Only columns 0,...,r-1 are changed by the
suffix. The change in column h first occurs at row n-r+h+1, is nonzero
there, and is zero in earlier rows. The two unchanged alternating
vectors are independent on the first n-r>=2 rows. The r changed tails
form a triangular independent family on the final r rows. Thus the rank
at -1 is r+2, and every h<r is independent of all later columns there.
In a relation with earlier coordinates zero, R_h(-1)=0. No nonzero
monomial has this property, at any order or cutoff.

For h>=r the surviving columns agree exactly with the zero-word columns.
The full integral lower-profile kernel for that matrix has Z[Y]-basis

    G^j_(j+m)=(-1)^m Y^(n^2-jm)[n,m]_Y,
    0<=j<=n, 0<=m<=n.

Here and below coordinates not displayed are zero. The Gaussian product
identity proves the equations. The normalized entry Y^(-o_k)G^j_k
has lowest degree floor((k-2j)^2/4). Its even bottom jets form the
diagonal matrix with entries (-1)^j. Over Z[Y,Y^-1], eliminate columns
0,...,n using the triangular monomial heads Y^(n^2). The remaining n
columns are nonsingular over Q(Y): after monomial row and column
scalings their matrix is a Vandermonde on distinct powers of Y.
The remainder must therefore vanish. This gives a Laurent integral
combination of the G^j for every integral kernel row.

If a combination had a negative smallest coefficient order, multiply
by a suitable power of Y to make that order zero. The lower-profile
condition on the row would force its bottom jet to be zero. The
independent even bottom jets then force every leading coefficient to
vanish, a contradiction. Thus all combination coefficients are in Z[Y].
This proves the full basis assertion, not just generation of a submodule.

Every nonzero row begins at h<=n, since vanishing in all the triangular
pivot coordinates would force every combination coefficient to vanish.
For a row beginning at h, triangularity forces every earlier combination
coefficient to vanish and R_h=Y^(n^2)a_h(Y). Therefore
delta>=floor(h^2/4)>=floor(r^2/4). The row G^r attains equality. Direct
degree calculation gives shifted degree -j(n-j)<=0 and H<=2^n for G^j.
The same is true of G^(r+1). The relevant zero block has length 2n,
so [[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|L12109]] supplies independence of their complete originals.
[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] supplies the displayed full price.

For j=r,r+1 put eta_j=tau q^(-j)=zq^(8n-j). Nonnegative Gaussian
coefficients and [n,m]_q<=binom(n,m) give

    sum_(k>j)|G^j_k(q)|tau^(k-j)/|G^j_j(q)|
       <=(1+eta_j)^n-1.

Since j<=n-1, n eta_j<=nzq^(7n+1)<1/8 for n>=4. The last expression
decreases with n, because (n+1)q^7/n<1, and its n=4 case is an exact
integer comparison. The binomial sum is at most n eta_j/(1-n eta_j)<1/7.

Finally, for n_j=4*2^j set epsilon_a=1 on each [8n_j+2,9n_j), zero
elsewhere. The local windows are disjoint. At order n_j it has r=n_j-2,
so the minimum excess is floor((n_j-2)^2/4). This refutes a uniform
all-order subquadratic excess bound, but not selection of other cofinal
orders. The fixed-prefix finite checks retain all earlier bits at
n=4,8,16,32. At n=32 the two rows have height 601080390, excesses 225
and 240, strict ternary surpluses 16397 and 16337, and fully charged
quinary surpluses -22721 and -22445. This repaired family is already
within the constant-block class; it does not supply arbitrary H2 sources.
