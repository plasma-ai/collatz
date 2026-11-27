---
name: theory/models_computation/growing_burst_arithmetic/L8207_mixed_native_borders/_proof
title: "A mixed Hankel border identity"
desc: "The proof at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# A mixed Hankel border identity

***

Apply the Desnanot--Jacobi identity to the matrix defining D_(l+1)^u(j), removing its first and last rows and columns. The two off-center borders are

    E_l(j)=(q/p)D_l^u(j+1)-(R/p)(-1)^l H_(l+1)(j).

This follows by replacing its u entries by (q/p) times the next u entry minus (R/p) times the corresponding d entry. The Jacobi identity reads

    D_(l+1)^u(j)H_l(j+2)
      =H_(l+1)(j)E_l(j+1)-H_(l+1)(j+1)E_l(j).

The R terms cancel. Multiplication by p gives the stated identity even when minors vanish. For l=0 it is also the original recurrence at two adjacent indices with the carry eliminated.

## Two native updates

For the ordinary shortcut chart d_j=epsilon_j g_j, g_j=3^(j-S_j), Y_j=g_j n_j, the updates are

    2Y_(j+1)=3Y_j+d_j, g_(j+1)=3g_j-2d_j.

Set G_l=D_l^g and E_l=2^(-l)D_l^Y. The integer cofactor row of the first l rows annihilates d for l transitions; its convolved Y state therefore shows 2^l divides D_l^Y. Both normalized borders obey

    3U_(l+1)(j)H_l(j+2)
      =H_(l+1)(j)U_l(j+2)-H_(l+1)(j+1)U_l(j+1).

For integer coprime p,q in the binary chart, the same argument gives q^l dividing D_l^y. There is also the exact identity

    D_l^u(j)/q^l=(-1)^l H_(l+1)^u(j)/R^l

when R!=0, where H^u is the Hankel determinant of u. Multiply each row of the u Hankel matrix, from bottom upward, by q and subtract p times its preceding row; then move the first u row to the bottom. The resulting l rows are R times the d rows, proving the formula. This normalization gives no independent extra conductor.

The carry R cancels from the mixed identity. Consequently the identity alone does not distinguish the positive ternary map from its signed or quinary controls, and it gives no positive-price bound.
