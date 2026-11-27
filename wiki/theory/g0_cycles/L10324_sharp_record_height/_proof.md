---
name: theory/g0_cycles/L10324_sharp_record_height/_proof
desc: Record inequalities bound every prefix exponent sum, and one positive exponent word attains all bounds.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# theory/g0_cycles/L10324_sharp_record_height/_proof

***

**Verification record.** Author-recorded proof only; no independent review.

Let $S_j=\sum_{i<j}e_i$ and $u_j=3^j/2^{S_j}$. A record at zero
means $u_j>\rho$ for $1\le j<K$. Equivalently,
$S_j<E-(K-j)L$. Since no positive integer multiple of $L$ is an integer,

$$
S_j\le E-\lceil(K-j)L\rceil. \tag{1}
$$

Composing the unit rows gives

$$
y_0=\frac{\rho}{3(1-\rho)}\sum_{j=0}^{K-1}\frac1{u_j}.
$$

Each term increases with its $S_j$. Applying (1) at every proper index
gives exactly $y_0\le H_{\rm sharp}$. Each term
$3^h/2^{\lceil hL\rceil}$ is less than one, as is $\rho$, so
$H_{\rm sharp}<H$.

The proposed maximizing prefix sums form a valid word. For $K\ge2$
the first increment is positive because $E\ge\lceil KL\rceil$,
all internal increments are one or two because $1<L<2$, and the last
increment is $\lceil L\rceil=2$. For $K=1$ the sole increment is
$E>0$. Equality in (1) leaves every proper gain strictly above $\rho$,
and every term in the fixed-point sum attains its bound. The fixed
point and its propagated values are positive because the forcing is
positive and $\rho<1$. This proves attainment in the stated domain.

The maximizing word need not belong to a restricted domain of simple
cycles above one. The upper bound still applies to that restricted domain,
but attainment there is not asserted.
