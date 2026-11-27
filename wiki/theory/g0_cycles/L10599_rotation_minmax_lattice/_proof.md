---
name: theory/g0_cycles/L10599_rotation_minmax_lattice/_proof
desc: "The complete translated min-max lattice of source heights is characterized by pair differences and cyclic window bounds, with an exact least majorant."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10599_rotation_minmax_lattice/_proof

***

Every generator satisfies the pair inequalities. A constant shift preserves
them. If a coordinatewise minimum at j is supplied by a vector a, then
min(a_i,b_i)-min(a_j,b_j)<=a_i-a_j<=d_ij. The analogous maximum proof
chooses the vector supplying coordinate i. Thus every finite lattice
expression satisfies the inequalities.

For any integer h, the expression

    P(h)_j = max_i min_l(H^l_j+h_i-H^l_i)
           = max_i(h_i-d_ij)

belongs to C. The i=j term gives P(h)>=h. If h satisfies all pair bounds,
each term is at most h_j, hence P(h)=h. This proves sufficiency. If g in C
dominates h, then g_j>=g_i-d_ij>=h_i-d_ij for every i, so g>=P(h).
This proves that P is the least majorant, including arbitrary integer shifts
and arbitrarily large finite supports.

For a cyclic interval starting at i and ending at j, write E for its source
sum. The sum of v on that interval is E+h_j-h_i. The difference
H^l_j-H^l_i is the source sum on the rotated interval minus E. The pair
inequalities in both directions are therefore exactly the stated upper and
lower window inequalities. The length-one lower bound is at least one.
All targets have total A. Repeating the operation with a returned word
cannot enlarge the original source window bounds.

The identity for P gives

    P(h)_j-h_j = max_i(h_i-h_j-d_ij).

This lies in [0,rho(h)]. If rho(h)<=w, take p=P(h), t=p-h. Conversely,
if h=p-t with p in C and 0<=t_i<=w, then
h_i-h_j<=d_ij+t_j-t_i<=d_ij+w. This proves both directions.

This theorem concerns height expressions and positive exponent words. It
does not assert full-determinant admission or a maximum bound for arbitrary
min-max expressions. A pure minimum has the stronger rank conclusion of
L10595; a maximum or a mixed expression need not have it.
