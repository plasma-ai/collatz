---
name: research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/residues_and_pins
desc: "Exact prefix residue wraps, their digit charge, and the closed-source real pin with every cyclic context divisor retained."
tags: []
sources: []
created: 2026-10-27T19:44:44Z
updated: 2026-10-27T19:44:44Z
---

# research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/residues_and_pins

***

These are author-derived identities for one ordered source. The
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|exact evidence]]
checks their finite fixtures. Their use in the
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/_index|cycle-exclusion sketch]]
still requires a uniform nonzero selection with a strict height bound.

## Appending an exact ordinary row

For unit odd rows 3x_i+1=2^{e_i}x_{i+1}, let B_j be the sum of the
first j exponents, and put S_0=0, S_{j+1}=3S_j+2^{B_j}. Then

    2^{B_j}x_j=3^j x_0+S_j.

The exact prefix has a unique ordinary starting class modulo
M_j=2^{B_j+1}, since its odd terminal condition is
3^j x_0+S_j=2^{B_j} modulo M_j. Let r_j be its least positive odd
representative and y_j its terminal label. The empty prefix has
r_0=y_0=1. Appending exponent e=e_j yields

    r_{j+1}=r_j+M_j u_j,                0<=u_j<2^e,
    3^{j+1}u_j=(2^e-3y_j-1)/2          modulo 2^e,
    y_{j+1}=(3y_j+1+2*3^{j+1}u_j)/2^e.                 (1)

The congruence has a unique solution because 3 is odd. If
a=v_2(3y_j+1), then u_j=0 exactly when a=e. Otherwise

    v_2(u_j)=min(a,e)-1.                                (2)

Indeed, subtracting terms of unequal valuation in 2^e-(3y_j+1)
gives (2), and multiplication by the odd inverse does not change it.
When a=e, the congruence's right side is zero modulo 2^e.

For one positive ordinary starting integer m following these rows,
write m=r_j+M_j t_j with t_j>=0. Equations (1) give

    t_j=u_j+2^{e_j}t_{j+1},
    x_j-y_j=2*3^j t_j,
    m-1=sum_{i<J}M_i u_i+M_J t_J.                       (3)

Once M_J>m, t_J=0 and all later wraps vanish. Thus the nonnegative
sum is a finite binary digit expansion of m-1. Closure does not turn
it into a signed sum with a contradictory total. It remains possible
to use additional closed-source information, but (3) alone supplies
no strict height increase around the cycle.

## First contraction and its exact scope

At the first j with 2^{B_j}>3^j, put B=B_j and D_1=2^B-3^j.
If m is the minimum of one positive ordinary unit cycle, then

    x_j=m+2kappa,  0<=kappa<j/6,
    D_1 m=S_j-2^{B+1}kappa.                              (4)

The proof of [[theory/g0_cycles/L2958_first_contraction_localization/_index|L2958]]
uses the exact first assertion of L2921, with its stated source
qualification, to establish 6D_1>j. It follows that m<2^{B+1}
and r_j=m. Every subsequent append is frozen. For a nontrivial cycle
the same qualified logarithm estimate gives, at any contracting
prefix of length t,

    m<(2^{18433}/3)t^{17/3}.                              (5)

This bounds the minimum, not the maximum or the period. At a seam-only
first contraction, j=K and kappa=0; the identification of r_K with
S_K/(2^A-3^K) is ordinary closure itself. At an interior contraction,
the [[theory/g0_cycles/L2961_first_contraction_split_denominators/_index|two shorter fixed-point denominators]]
remain explicit. Neither case acquires a new sign law from (3).

The open path from 27 to 377 shows that charges may finish before
the first contraction. The two-block and opposite adjacent-transfer
controls in the
[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|closed-context analysis]]
retain their full weights and forcing. In particular an adjacent
transfer need not move the least residue in a fixed direction.
These are tests of the proposed charge implication, not countercycles.

## The full closed-source real pin

For literal rows 3x_i+c=2^{e_i}x_{i+1}, define

    f_i=B_i-i log_2(3),  f_0=0.

Multiplying the affine prefix identity by 3^{-i} gives the exact sum

    2^{f_i}x_i=x_0+(c/3)sum_{t<i}2^{f_t}.                (6)

Closure at K, with A=B_K and D=2^A-3^K, gives

    Q=x_0 D/3^K=(c/3)sum_{t<K}2^{f_t}.                  (7)

For c>0 and 0<=i<K, (6)--(7) imply

    x_0 <= 2^{B_i}x_i/3^i < x_0*2^A/3^K.               (8)

For c<0 the inequalities reverse, including which endpoint is strict.
The sign follows from the literal forcing, even for negative labels;
there is no replacement of a negative source by a positive one.

For a positive unit source, put a_i=2^{-f_i}. Subtracting the two
expressions in (6), whose partial sums lie in [0,Q), gives

    |x_i-x_j| < x_0 |a_i-a_j|+Q max(a_i,a_j).            (9)

Every term in this real bound belongs to the same closed source.
Its global Q is charged in full; deleting it would turn an exact
pin into an unjustified local height estimate.

## The two-prime divisor and its possible strictness

Suppose phases i,j share h immediately preceding exponents and
some immediately following exponents of total weight F. Subtraction
of those actual affine rows shows, for ordinary labels,

    2^{F+1}3^h divides x_i-x_j.                           (10)

The final odd labels supply the extra factor two. The backward rows
supply 3^h, and the factors are coprime. For a nonzero ordinary
integer z, its two-prime norm

    N(z)=|z|_infinity |z|_2 |z|_3

is at least one. Thus (9) below the divisor in (10) is a strict
conditional certificate. The height comparison and nonzero selection
must both be proved.

The common-context divisor need not equal the exact divisor. If the
first unequal future exponents are e,e', subtracting their next rows
gives exactly

    v_2(x_i-x_j)=F+min(e,e').                             (11)

This identity also holds for rational labels that are units at two.
At three, cancellations beyond a common past must be computed or
proved; a count of matching exponents alone does not supply them.
The [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons|exact pair tests]]
show both the usefulness and the limits of retaining those valuations.

For multiplier five, use five in (6) and in the backward divisor.
The norm can still be taken at two and three, but a factor of five
cannot be silently counted as a factor of three. All native controls
and literal offset clearings remain compatible with their integer
norm floors.
