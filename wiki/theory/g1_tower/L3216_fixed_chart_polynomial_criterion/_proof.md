---
name: theory/g1_tower/L3216_fixed_chart_polynomial_criterion/_proof
desc: One fixed admissible coordinate converts complete operator decay into a positive-power gain exceeding the subpolynomial ceiling.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# theory/g1_tower/L3216_fixed_chart_polynomial_criterion/_proof

***

Let $w=(3,1)^t$. At each chosen cut put $z_N=B_NU_Nw=(a_N,b_N)^t$.
By hypothesis this is primitive, has odd slope and satisfies the ternary
character. Its value at the same integer $M$ is divisible by $Q_N$.
It is nonzero, since $a_NM+b_N\equiv b_N\not\equiv0\pmod3$.

The chosen lift has cost at most $Q_N C_N g_*(w)$. Clearing its rational
coefficients gives an integral kernel row with image $Lz_N$, full image
gcd $L$, and divided cost equal to the rational cost, by L3214. In
particular the optimal quotient cost $h_{D_N,N}(z_N)$ is at most this
constructed cost. The primitive valuation is at least $H_N$, so

$$
\frac{2^{v_2(a_NM+b_N)}}{h_{D_N,N}(z_N)}
\ge\frac1{C_Ng_*(w)}
\ge\frac{N^\epsilon}{K g_*(w)}.
$$

The original-coordinate form $(a,b)$ corresponds to the carry-coordinate
pair $(a,b-a)$; this unimodular change preserves primitivity and gives
$(M+1)a+(b-a)=aM+b$. Thus L3195 applies with its precise original-bank
convention and arbitrary cutoff $N>D_N$. With exponent $\epsilon/2$
it bounds the left side by
$C_{M,\epsilon/2}(D_N+2)^{\epsilon/2}$. Since $D_N<N$, this is
incompatible with the displayed lower bound on a cofinal sequence.

For the quadratic sufficient condition, use the matrix $W_N$ of the
least-quadratic lift, so $W_N^tW_N=H_{D_N,N}$. Its normalized l1 cost
in the new chart is $\|W_NY_Nw\|_1$. L3213, with $D_N+1$ coefficient
coordinates, bounds its squared operator by

$$
(D_N+1)\operatorname{tr}(G_*^{-1}Y_N^tH_{D_N,N}Y_N).
$$

The stated trace estimate therefore gives the first hypothesis. The old
chart is fixed throughout; no iteration of rectangular lifts is used.
All assertions remain conditional on the missing decay estimate.
