---
name: theory/g1_tower/L3440_rank_two_character_minimum/_proof
desc: Gauss reduction bounds one coefficient by one; convexity resolves the remaining residue classes exactly.
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# theory/g1_tower/L3440_rank_two_character_minimum/_proof

***

Let v,w be the reduced basis in the statement and D=|det(v,w)|.
Reduction gives |cos(angle(v,w))|<=1/2, because ||v||_2<=||w||_2.
Consequently sin(angle(v,w))>=sqrt(3)/2. At least one basis row has
nonzero character, and

    R<=sqrt(2)||w||_2,
    R||v||_2/D<=sqrt(8/3)<2.

For a vector xv+yw with L1 norm at most R, perpendicular projection
to the orthogonal complement of v gives

    |y|D/||v||_2<=||xv+yw||_2<=||xv+yw||_1<=R.

Thus |y|<2. A character minimizer exists, and its norm is no greater
than R since R is attained by an escaping basis row. It is therefore
among y=-1,0,1.

For fixed y the function

    F_y(x)=|x v_1+y w_1|+|x v_2+y w_2|

is convex, piecewise linear, and tends to infinity as |x| tends to
infinity. Its breakpoints are -y w_i/v_i for nonzero v_i. The
admissible integers x form either all integers, no integers, or two
classes modulo 3. On each interval between breakpoints the function
is linear. A minimum on the admissible integers is therefore attained
at an admissible integer nearest a breakpoint on one of its sides.
If the real minimum has a flat interval, either it contains an
admissible integer, in which case an admissible integer nearest an
endpoint also belongs to it, or the adjacent admissible integer outside
the interval supplies the minimum. Empty admissible sets for a given
y are skipped. This proves the finite rule, including y=0.

The two permitted residue classes have gaps of at most two integers.
An implementation may use floor(-y w_i/v_i) and its two neighbors
on either side, filtering by the character; including an additional
neighbor or x=-2,...,2 changes no conclusion. All operations can be
integer comparisons, Euclidean divisions, and unimodular basis changes.
The weighted norm |a|+243|b| becomes L1 after the injective scaling
(a,b) to (a,243b), so the same proof applies to that image lattice.

For the control, put t=3^U Omega. The generating rows (2^E,0) and
(-243t,t) have determinant 2^E t. Every integer combination satisfies

    a+243b=0 modulo 2^E.

If 3 does not divide a, then 3 does not divide a+243b, so that
integer is nonzero. Hence

    |a|+243|b|>=|a+243b|>=2^E.

The first generating row has a nonzero residue modulo 3 and attains
the bound. This is an exact example for every E,U,Omega in the
statement, including arbitrarily large or small odd residual index.
