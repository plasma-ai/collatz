---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/divided_columns
desc: "An elementary paired q-factorial column proof of the lower Hankel divisor."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/divided_columns

***

This alternative proof gives the lower divisibility in
[[theory/g1_tower/L3223_paired_quadratic_hankel_divisor/_index|L3223's exact divisor theorem]].
The theorem's two-branch proof supplies the reverse divisibility.
Here $c=q^4$ is a recurrence constant, not the contact count.

For P2 put

    e_k=k(k+1)/2+floor(k/2)ceil(k/2),
    q=2/3, r=q^3, c=q^4, f_k=q^e_k.

Then f_(k+2)=c r^k f_k and

    f_(k+2i)=c^i r^(ik+i(i-1)) f_k.                        (9)

Work in R=Z[1/6]. For j>=0 and a starting moment s, let

    beta_j(Y)=product_(a=0..j-1)(Y-r^(s+a)).

Replace Y^i in beta_j by X^(2i)/(c^i r^(i(i-1))), and multiply the result
by c^j r^(j(j-1)). The resulting polynomial is monic of degree 2j.
Its moment at row k=s+i is a unit times

    f_k product_(a<j)(r^k-r^(s+a)).

Do the same with starting moment s+1 and multiply the polynomial by X
to obtain a monic degree-2j+1 column. Its moments have the analogous
product at k+1. In either case every row is divisible in R by

    F_j=product_(a=1..j)(r^a-1).

Indeed for i>=j the quotient is a unit times the Gaussian binomial
polynomial [i choose j]_r; for i<j the product is zero. That the quotient
is in Z[r] follows inductively from the Gaussian binomial recurrence.
The monic even/odd polynomials form a unimodular change of the original
consecutive columns. Every h-column determinant therefore contains

    D_h=product_(j=1..floor((h-1)/2))(3^(3j)-2^(3j))^(h-2j)  (10)

up to a unit of R. This proves D_h divides the maximal-minor ideal of
each such h-row Hankel rectangle.

## Adjacent-square calibration

For $1\le h\le25$, the two adjacent square determinants starting
at moments $f_1$ and $f_2$, after removing their two- and
three-parts and dividing by $D_h$, are coprime. The exact
evidence reconstructs those determinants and checks this finite
statement. No all-order adjacent-square coprimality claim is made
or needed: L3223 uses all maximal minors and its residue-branch
argument.
