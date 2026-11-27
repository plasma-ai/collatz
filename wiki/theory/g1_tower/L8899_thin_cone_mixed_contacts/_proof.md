---
name: theory/g1_tower/L8899_thin_cone_mixed_contacts/_proof
title: "Proof: Paid value and derivative contacts in a thin cone"
desc: "A second homogeneous contact condition is affordable for G=o(S), but does not price the leading coefficient or the nonzero residual class required by a conjugate argument."
tags: []
sources: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:15:00Z
---

# Proof: Paid value and derivative contacts in a thin cone

***

For each fixed $\varepsilon>0$, every monomial of $F^k$, $k\le2$,
lies below $\beta\le\varepsilon\alpha+C_\varepsilon$.
Use the $3(L+1)^2$ coefficients of $P$ and impose both sets of
homogeneous integer contact equations. At $\varepsilon=1/100$,
the sum of the two clipped row areas divided by $L^2$ is

$$
 \left({169\over50}-{128\over101}\right)
 +\left({169\over200}-{9\over202}\right)
 ={11769\over4040}<3.
$$

The fixed intercept and boundaries contribute $O(L)$ rows. Entries
in both matrices are $O(L^2)$; differentiating in $Z$ costs at most
two. The collision argument in the
[[theory/g1_tower/L8897_critical_quadratic_image/_proof|quadratic image proof]]
therefore works with $H=L^{140}$, because

$$
 4\,{11769\over351}<140.
$$

Divide the common $(Y-2)^t$ factor. It divides $P_Z$ too, preserves
both formal orders, and does not increase height. After setting $Y=2$,
remove the common $(3X-2)^s$ factor. It also divides the derivative;
the weighted division argument in that same proof loses at most one
bit from each contact per division. This gives $T=2K-s$ and
$T'=K-s$, a nonzero image, and

$$
 W\le9\,3^{L-s}L^{140}(2^{L-t+1}-1).
$$

Consequently

$$
 T-\log_2W\ge(8/5-\log_2 3)L
       +(\log_2 3-1)s+t-O(\log L).
$$

The first coefficient is positive by $3^5<2^8$.
The leading coefficient of $V$ can vanish or have large dyadic
valuation; the construction fixes neither it nor any odd residual
class. Thus the two contact bounds alone do not justify a common-root
depth equal to $K$ or specialized nonvanishing.


## Verification record

Author-recorded argument. No external value theorem, independent review, or
whole-target proof is asserted. Finite exact evidence supplements the proof.
