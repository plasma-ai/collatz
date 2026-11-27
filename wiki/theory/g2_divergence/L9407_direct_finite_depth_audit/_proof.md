---
name: theory/g2_divergence/L9407_direct_finite_depth_audit/_proof
title: "A direct finite audit certifies the full depth envelope — proof"
desc: "The terminal height bounds every later run score using the positive constant log2(32/27)."
tags: []
sources: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T19:08:25Z
---

# A direct finite audit certifies the full depth envelope — proof

***

For every positive integer $z$, $T(z)+1\le(3/2)(z+1)$ and
$v_2(z+1)\le\log_2(z+1)$. Put $\gamma=\log_2(32/27)>0$.
For every $u\ge0$,

$$
3d(t+h+u)-2(h+u)
\le3\log_2(y_{t+h}+1)-2h-\gamma u\le V.
$$

The checked prefix has scores at most $V$ as well, proving $D(t)\le V$.
This tail estimate tends to minus infinity, so the maximum defining $D$
exists. The same estimate starting at $t$ shows that the terminal inequality
holds by any integer $h\ge\max(0,(3\log_2(y_t+1)-V)/\gamma)$.
At its first occurrence the prefix condition is necessary if $D(t)\le V$,
and sufficient by the argument above. Each $d$ is obtained from the current
ordinary integer, so an odd endpoint needs no additional unseen bits.

For the positive-five map, the same numerical test need not control the
future. At $y_0=1,V=3,h=0$ the prefix score and cube bound both equal $3$
in logarithmic form, but $y_1=3$ gives score $3v_2(4)-2=4>3$.
The negative constant replacing $\gamma$ prevents the argument.
For $3x-1$, $v_2(y+1)$ is not the remaining odd-run coordinate.
The native cycles therefore remain controls rather than excluded paths.
