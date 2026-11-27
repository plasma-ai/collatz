---
name: theory/g0_cycles/shifted_gcd/L2735_raw_difference_bound/_refutation
title: "A closed counterexample to the raw size recipe"
desc: "Author-recorded argument for L2735, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T14:38:35Z
---

# A closed counterexample to the raw size recipe

***

Take the word

    (1,3,1,3,3,1,1,1,1,1,3,1,1,1,1,1,1,1,1,3,1,
     3,1,3,1,1,1,1,3,1,1,3,1,1,1,3,3,1,3,1,1).

It has K=41, E=65, H=2 and

    D=q=420491770248316829,  tau=1,  G=6,
    min_i n_i=75740447711443774627 > q.

The finite refutation reconstructs all 41 ordinary numerators by C_i=2M T_i-D,
checks their oddness and coprimality with q, all adjacent equations including
the return, and their distinctness. Distinctness proves primitivity. It then
checks all 820 unordered differences and all individual T_i. The exact minimum is

    B_raw=141403349055077137,
    M B_raw=424210047165231411>D.

Thus even adding single points to the raw-difference recipe fails. This is
an exhaustive finite witness check, not a search cut off before closure.
The actual shifted-gcd ratio is 3/D, far below one.

Normalizing each T_i before taking differences gives the smaller certificate
70257620263160203, which succeeds. This word does not refute the union;
[[theory/g0_cycles/shifted_gcd/L2739_union_certificate/_index|L2739 has a separate closed counterexample to that stronger recipe]].
The exact witness and integer checker are retained with the shared evidence.
The finite refutation is author-recorded, without independent review.
