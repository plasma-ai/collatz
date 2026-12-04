---
name: theory/g0_cycles/L2842_virtual_unit_phase_separation/_proof
desc: "A sign-preserving virtual unit pair with positive complementary sum has phase below zero or above two."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T15:58:34Z
---

# theory/g0_cycles/L2842_virtual_unit_phase_separation/_proof

***

Write $q=2^h$, $T=2^a$, $P=qT$ and $U=x-qy$.
An odd negative integer $z$ has $3z+1<0$; an odd positive one
has $3z+1>0$. Exact division by a positive power of two preserves
these signs at every step. Also $B,C>0$.

If $y=-z<0$, then $Y<0$, $x=S+qz$ and $U=S+2qz>0$.
The second half equation gives

$$C=Aqz+TY<Aqz.$$

When $\xi>0$, its definition requires $G<0$, and therefore

$$0<C-B<C<Aqz,\qquad
\xi=\frac{A(S+2qz)}{C-B}>2+\frac{S}{qz}>2.$$

If $x=-z<0$, then $X<0$, $U=-S-2z$ and the first half equation
gives $B=Az+PX<Az$. A positive phase now requires $G>0$, so

$$0<B-C<B<Az,\qquad
\xi=\frac{A(S+2z)}{B-C}>2+\frac Sz>2.$$

The virtual hypothesis and $S>0$ make $U$ nonzero. Thus, with
$G\ne0$, the phase is nonzero and either negative or above two.
The case $G=0$ has no defined phase; the difference recurrence
$TU_t=AU+G$ preserves its nonzero sign.

The proof uses negative endpoints. It does not exclude a positive
ordinary pair, for which those strict endpoint bounds reverse.
The same sign argument works at positive unit multiplier five and,
with $dB,dC$ in the formula, for particular positive-forcing paths
that preserve sign. It is not a multiplier-three source exclusion.
