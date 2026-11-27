---
name: theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/_proof
title: "Unbounded center-height rebates have a pole at 3: proof"
desc: "Author-recorded argument for L5004, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Unbounded center-height rebates have a pole at 3: proof

***

All logarithms are to base 2; alpha=log2(3).

A natural attempted repair is

    q_c^h(n)=v2(n+c)-log2(c+1)+h(v3(c+1)).

Any h unbounded above on the nonnegative integers makes the supremum over c
infinite already at n=3. For r>=1 put

    k_r=1+2*3^(r-1),       c_r=2^k_r-3.

Then v2(3+c_r)=k_r and v3(c_r+1)=r. The latter follows from
c_r+1=2*(4^(3^(r-1))-1); cubing increases the valuation of x-1 by exactly
one when x=1 mod 3. Moreover

    q_(c_r)(3)=log2(2^k_r/(2^k_r-2))>0,
    q_(c_r)^h(3)>h(r).                                (19)

This includes an arbitrarily small positive linear rebate, not only the
full rebate r*alpha. The counterexample is at the fixed convergent integer
3->5->1. The screen checks r=1,...,9 exactly. It separately reproduces
the full-rebate pole at n=11; (19) is the stronger retained obstruction.
An unbounded positive correction based only on v3(c+1) is therefore not a
repair of a finite pointwise potential.
