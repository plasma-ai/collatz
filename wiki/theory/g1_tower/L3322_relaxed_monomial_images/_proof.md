---
name: theory/g1_tower/L3322_relaxed_monomial_images/_proof
desc: |
  Exact omitted-term orders and a two-row determinant identify the
  odd-saturated monomial image with its full scalar congruence lattice.
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/g1_tower/L3322_relaxed_monomial_images/_proof

Since $p_j>p_{j-1}\ge0$, each of $p_j$, $p_{j-1}+t$ and $t$ is
strictly smaller than $L=p_j+t$. Thus $t\le D<L$. The first numerator
has degree $p_j\le D$, and the second has degree $p_{j-1}+t\le D$.
Their denominators have degrees zero and $t$. The first omitted support
is $L$ in both products, so both contacts are at least $L$.

The series converges in $\mathbb Z_2$ at $\xi=2/a$, since $a$ is odd
and $p_i+G_i$ tends to infinity. Write

$$
u_h=a^{D+k}B_h(\xi),\qquad v_h=2^k a^D A_h(\xi).
$$

All four coordinates are integers. In the first residual the leading
omitted term has order $k+p_{j+1}+G_{j+1}$. In the second it has order
$k+t+p_j+G_j=W$. Later terms have strictly larger order, so

$$
v_2(v_0-\alpha u_0)=W+G_{j+1}-G_j,\qquad
v_2(v_1-\alpha u_1)=W.
$$

In particular the two rows lie in $\Lambda_W(\alpha)$. Their determinant
is obtained by cancelling the common prefix through $j-1$:

$$
u_0v_1-u_1v_0
=-c_j2^{k+t+p_j}a^{2D+k-t-p_j}.
$$

The exponent of $a$ is nonnegative because $D\ge\max(p_j,t)$. The
determinant is nonzero and has dyadic order $W$.

For completeness, the odd saturation of any nonsingular integer row
lattice has index equal to the power of two dividing its determinant.
Indeed Smith normal form reduces its quotient to cyclic groups; inverting
odd integers removes exactly the odd primary parts. Thus the displayed
two-row saturation has index $2^W$. It remains in
$\Lambda_W(\alpha)$, because multiplying or dividing a congruence by
an odd integer preserves divisibility by $2^W$. The latter lattice also
has index $2^W$: the map $(u,v)\mapsto v-\alpha u\pmod{2^W}$ is
onto. Containment and equal indices prove equality.

An integer point in this saturation is an odd rational combination of
the two rows, hence is lifted by the same combination of the two actual
polynomial pairs. Their degree and contact bounds are preserved. Finally
$W=k+p_{j+1}+G_j$ tends to infinity.

The proof uses neither an ordinary integer bank nor a size estimate for
the lifted coefficients. Those are additional ingredients in any
application to integer orbits.
