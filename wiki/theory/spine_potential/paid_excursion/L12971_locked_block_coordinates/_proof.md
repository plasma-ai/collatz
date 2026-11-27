---
name: theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_proof
title: "L12971: Exact locked block coordinates"
desc: "Exact locked block coordinates."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12971: Exact locked block coordinates

***

Write W=x+1. An odd shortcut step sends W to3W/2; an even step sends
W to(W+1)/2. The offsets satisfy the companion equations t->3t/2 and
 t->(t-1)/2. Positivity and the strict upper bound imply odd iff t<1
at each nonterminal time; t=1 would give either zero or the excluded upper
endpoint on the following step. After an even step t is in(0,1/4).

Exactly k odd steps mean v_2(W)=k. The real run has
(3/2)^k*t in(1,3/2), so k>=4. Dividing both return equations by the
next power of2 gives the stated V and delta recurrences. In particular,
a_j=2t_(s_(j+1)) is in(0,1/2).

Composition gives the same affine numerator C_j in the positive integer
and negative real coordinates. The two formulas follow by subtraction.
The index identity follows by telescoping the differences k_(i+1)-k_i.
The terminal restriction is precisely

    2^D_j/3^k_j < 3^K_j*delta_0-C_j < 3*2^D_j/(2*3^k_j).

It has the stated length. It can contain at most one integer in the class
C_j=-3^K_j*V_0 modulo2^D_j; uniqueness is not nonexistence.

For zeta_j=V_j+delta_j and P_j=3^k_j*zeta_j,

    floor(P_j)=3^k_j*V_j+1,   frac(P_j)=a_j,
    v_2(floor(P_j))=k_(j+1)+1.

The inverse reconstruction from these floors and all the stated positive
fractional windows gives the same finite native blocks. It supplies no
infinite positive admission bound. D_j includes the current valuation,
whereas s_j is elapsed shortcut time. Neither V_j<2^D_j nor V_0<2^D_j
may be substituted for the original-time condition2^s_j>m.
