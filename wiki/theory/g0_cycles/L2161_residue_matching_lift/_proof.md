---
name: theory/g0_cycles/L2161_residue_matching_lift/_proof
desc: >-
  An affine integer parameter on each edge supplies positive odd endpoints
  in the prescribed residue class, with explicit one-sided error bounds.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# theory/g0_cycles/L2161_residue_matching_lift/_proof

Fix one row $my_i+c=2^e y_j$. Since $m$ is odd, choose the unique odd
$v_0\in\{1,3,\ldots,2m-1\}$ satisfying $2^e v_0\equiv c\pmod m$.
Then $u_0=(2^e v_0-c)/m$ is an odd integer. Every parameter $t$ gives

\[
 u(t)=u_0+2^{e+1}t,\qquad v(t)=v_0+2mt,
 \qquad mu(t)+c=2^e v(t).
\]

The rational center is the pair at
$t_*=(y_j-v_0)/(2m)$. Indeed the target agrees, so the source agrees
by the row equation. Moreover $t_*=h/q$ for an integer $h$:
the numerator $p_j-v_0q$ is even, and reduction of the row modulo $m$
shows it is divisible by $m$. These divisibilities combine since $m$ is odd.

Because $q$ is invertible modulo $M$, choose the integer residue
$r\equiv t_*\pmod M$, $0\le r<M$, and set

\[
 t=r+M\left\lceil\frac{t_*-r}{M}\right\rceil.
\]

Then $0\le t-t_*<M$. The integers $u=u(t)$ and $v=v(t)$ are odd,
and

\[
 0\le u-y_i<2^{e+1}M\le R,\qquad
 0\le v-y_j<2mM\le R.
\]

Their positivity follows from that of the centers. The congruence
$t\equiv t_*\pmod M$ gives $u\equiv y_i$ and $v\equiv y_j\pmod M$.
Thus $u\in D_i$, $v\in D_j$, and the original exponent is retained.

Perform this construction independently at every source rank. Since $\pi$
is a permutation, the resulting rank edges form a perfect matching.
For any subset $S$ of source ranks, its neighborhood contains $\pi(S)$,
which has size $|S|$. This proves all Hall inequalities directly, without
an appeal to the sufficiency direction of Hall's theorem. $\square$

The construction does not identify the target witness arriving at rank $i$
with the source witness leaving it. The distinction remains even when
$y_{i+1}-y_i>R+2$ for all adjacent ranks: the intervals are then disjoint
and any integer selections respect the order and the minimum gap, while
the two selections at one rank may still differ.
