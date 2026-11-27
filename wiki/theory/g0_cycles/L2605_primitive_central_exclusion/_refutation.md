---
name: theory/g0_cycles/L2605_primitive_central_exclusion/_refutation
desc: A primitive positive offset-871429 cycle refutes central-profile exclusion based on unit congruence and a minimum above the forcing.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2605_primitive_central_exclusion/_refutation

***

Take K=11 and

    e=(1,1,1,3,2,2,2,2,2,1,3),
    c=871429, d=72619, c=12d+1,
    Y=(919691,1815251,3158591,5173601,2049029,1754629,
       1533829,1368229,1244029,1150879,2162033).

Each literal row 2^e_i*Y_(i+1)-3Y_i equals c, including the closing
row. The values are positive, odd and distinct, their minimum exceeds c,
and their joint gcd with c is one. In increasing rank order,

    floor(a/d)=(6,1,0,0,1,1,0,1,0,6,13).

Every displayed quotient is zero or one modulo six. Consequently the
residues of a modulo 2d, 3d and 6d agree, giving the common profile

    H=(48263,943823,1415735,1687889,1177601,883201,
       662401,496801,372601,279451,1290605).

It differs from Y. Direct substitution gives

    A*H-c*1=871428*(1,-1,-2,4,-1,-1,-1,-1,-1,1,-5).

Every rank excess is a nonnegative integer, so all original floor
conditions hold. The full shared row matching and primitive integer
content therefore do not imply the proposed assertion.

The retained evidence reconstructs this source from the word, checks every
hypothesis and all three equal lifts, and does the same for four further
words with this c and d. Their sum-of-residues budgets exceed 2d. Hence
they do not refute the stricter central condition in
[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606]]. The new joint
areas on those five sources are respectively 32240, 24194, 9631, 12522
and 12522.

This d is not dyadic. The assertion restricted to dyadic d is not refuted
by these examples. Nor is a cycle of the literal positive-unit map
constructed: the forcing is 871429, not one.
