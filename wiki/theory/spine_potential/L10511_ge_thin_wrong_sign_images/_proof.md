---
name: theory/spine_potential/L10511_ge_thin_wrong_sign_images/_proof
title: "A determinant bound for small wrong-sign images \u2014 proof"
desc: "The zero-completed negative source confines wrong-sign images to a triangle; binary divisibility then forces collinearity below an exact threshold."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# A determinant bound for small wrong-sign images — proof

***

Complete the digits by zeros and take the real starting value $-\xi$.
The corresponding states are

$$
z_i=-\frac Rp\sum_{j=i}^{L-1}e_j\sigma^{j-i}\in[-1,0],
\qquad z_L=0.
$$

For a fitted $P$, $qY_{j+1}=pY_j$ for $0\le j<s$. Since
$|\sum c_i z_{s+i}|\le E(P)$, its initial state sum has absolute
value at most $\sigma^sE(P)$. The pencil identity therefore gives

$$
|RS-\xi N|\le q^d\sigma^sE(P).
$$

For $N>0,S<0$, this becomes $\xi N+R|S|\le T$, with
$T=q^d\sigma^sE(P)$. The nonnegative coordinates
$(\xi N,R|S|)$ lie in the triangle with coordinate sum at most $T$.
The absolute determinant of two such vectors is at most $T_1T_2$:
after division by the two $T_i$, each coordinate is in $[0,1]$,
and both products whose difference is taken lie in $[0,1]$.
Dividing by $R\xi$ proves the first bound. The multiple of
$q^{d+s}$ supplied by
[[theory/spine_potential/L10506_ge_source_pencil/_index|the Wronskian identity]]
must vanish under the stated strict threshold. If $d\le s$ the
Wronskian already vanishes identically, with the same conclusion.

This only bounds determinants of forms already in the small box.
Full rational rank of the unrestricted kernel does not supply two
independent images inside that box.
