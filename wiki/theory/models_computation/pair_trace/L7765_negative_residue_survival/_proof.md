---
name: theory/models_computation/pair_trace/L7765_negative_residue_survival/_proof
desc: "For every H>=5, three negative control cycles give three positive H-step coefficient survivors in the moving interval (2^H-18,2^H-1]."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:59:17Z
---

# theory/models_computation/pair_trace/L7765_negative_residue_survival/_proof

***

For the shortcut minus map, the cycles starting at $1,5,17$ are

$$
(1),\qquad (5,7,10),\qquad
(17,25,37,55,82,41,61,91,136,68,34).
$$

Every prefix in the displayed order has $3^{o_u}\ge2^u$, and the
full-cycle multipliers are $3/2$, $9/8$, $3^7/2^{11}>1$.
These integer inequalities, followed by repetition, prove infinite
coefficient survival for these three minus sources.

The plus map extended to integers obeys $T_+(-t)=-T_-(t)$.
Two integers congruent modulo $2^H$ have the same first $H$ parities:
at a common parity edge their difference is multiplied by either $1/2$
or $3/2$, so the remaining dyadic congruence loses one bit.
Thus $2^H-t$ and $-t$ have the same first $H$ parities. For $H\ge5$
the three positive representatives lie in the stated interval and survive.
No single positive source is asserted to realize these prefixes at all
horizons.

Put $q=2^H$, let $f_H(r)$ indicate coefficient survival on
$\mathbb Z/q\mathbb Z$, and define
$\widehat f_H(a)=\sum_r f_H(r)e(-ar/q)$.
For an interval $I$ of length $L$, put $S_I(a)=\sum_{m\in I}e(am/q)$.
Fourier inversion gives

$$
C_I(H)=Lp_H+q^{-1}\sum_{a\ne0}S_I(a)\widehat f_H(a),
\qquad p_H=q^{-1}\widehat f_H(0).
$$

For a translate containing the representatives, $C_I(H)\ge3$.
Taking absolute values now yields
$q^{-1}\sum_{a\ne0}|S_I(a)\widehat f_H(a)|\ge3-Lp_H$.
For each fixed $L\ge17$ the interval ending at $2^H-1$ is positive
and contains them once $H$ is sufficiently large.
The zero mode is not a differently selected reference measure.
