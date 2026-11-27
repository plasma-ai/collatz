---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions
desc: "Original-coordinate carry norms, source frontiers, simultaneous guards, least lifts, and the distinction between two precision conventions."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions

***

Use the shortcut map $T(M)=(3M+1)/2$ for odd $M$, and $M/2$ otherwise.
For a parity word, $E_j$ counts even letters before odd ordinal $j$.
The carry series has $c_0=2^{E_0}-1$ and
$c_j=2^{E_j}-2^{E_{j-1}}$ for $j>0$. At a normal cut $N=2n$, the
rational pairs with $\deg P,\deg B\le n$ and $Pf-B=O(q^{2n})$ form
a two-dimensional space. The map

$$\pi_n(P,B)=3^n(P(2/3),P(2/3)+B(2/3))$$

is invertible there. Define $h_n(z)=D_n(P_z)$ for its unique rational
preimage, where $D_n(P)=\sum_i2^i3^{n-i}|p_i|$.
These facts and the equality with the full primitive quotient norm are
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|the normal-cut result L3200]].

A certified horizon $H\ge2n$ and residue $\rho$ give $Q=2^H$ and
$B_H=\left(\begin{smallmatrix}1&0\\-\rho&Q\end{smallmatrix}\right)$.
The finite examples use $H=N+E_N+1$. Primitive odd-first $w$ correspond
exactly to primitive odd-slope frontier images $z=B_Hw$.
The primitive-three guard $\chi$ means $3\mid z_1,3\nmid z_2$;
in source coordinates it means $3\mid w_1,3\nmid w_2$. It implies
nonzero evaluation at every integer. A compatible rational root with a
denominator divisible by three is not thereby excluded.

The paired minimum is the least maximum cost of two independent admissible
primitive odd-first vectors, and its reciprocal is $G_{\rm pair}$.
Single minima with a specified root excluded are different quantities.
Allowed guarded charts are $U\in\mathrm{SL}_2(\mathbb Z)$ with first
row $(1,0)$ modulo two and $U_{12}=0$ modulo three. In a chart use
$g_n(w)=h_n(B_HUw)/Q$.

Let $I$ be the image of a saturated integral coefficient basis and $L(z)$
the least positive integer making $LP_z$ integral. Its image gcd is exactly
$L(z)$; the divided cost remains $h_n(z)$. With $\delta=v_2L(z)$ and
actual value valuation $\nu$, retain both

$$G_0=2^{2n-\delta}/h_n(z),\qquad
G_H=2^{\min(\nu,H)}/h_n(z).$$

They have ratio $2^{\min(\nu,H)+\delta-2n}$, not an implicit ratio one.
All prefix refinements and all forms in a closing argument concern the same
original positive integer. Formal words and separately chosen finite realizers
serve only the explicitly stated finite or conditional claims.
