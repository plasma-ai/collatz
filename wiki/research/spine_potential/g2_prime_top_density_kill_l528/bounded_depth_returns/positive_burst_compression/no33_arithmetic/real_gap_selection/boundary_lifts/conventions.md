---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions
title: "Original rows, boundary coordinates, and full prices"
desc: "The fixed binary word, integer coefficient body, boundary map, and unchanged original evaluation."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Original rows, boundary coordinates, and full prices

***

Fix one infinite binary word $\epsilon=(\epsilon_j)_{j\ge0}$. At order
$n\ge2$, put

$$
M=8n,\quad q=\frac89,\quad z=\frac{128}{243},\quad
C_j=\sum_{a<j}\epsilon_a,\quad
\Phi(h)=\frac{h(h-1)}2+C_{M+h}-C_M.
$$

All exponents used below are nonnegative. The original polynomial matrix is
$T_{i,k}=Y^{\Phi(i-k)}$, $1\le i\le n$, $0\le k\le2n$.
Let $K=\ker_{\mathbb Q}T(q)$ and $\Lambda=K\cap\mathbb Z^{2n+1}$.
An integral polynomial row means an element of $\ker_{\mathbb Z[Y]}T$.
At a degree cutoff $D$, its coefficient body is the exact integer kernel of
the zero-one equations obtained by collecting powers of $Y$ in $TR=0$.
A selected proper module additionally retains every one of its specified
integer linear equations on coefficients.

For a nonzero integral polynomial row $R$ of degree $d$, set

$$
r=9^dR(q),\quad E=68n^2+46n,\quad V=120n^2+75n+7,
\qquad t=q^Mz=\frac ab,
\quad a=2^{24n+7},\quad b=3^{16n+5}.
$$

No evaluated content is removed. Let
$S_j=\sum_{i=0}^j q^{\binom i2+C_i}z^i$. The original pair is

$$
\mathcal P(r)=(A,B)=
3^E\left(\sum_{k=0}^{2n}r_kt^kS_{M-k},\ \sum_{k=0}^{2n}r_kt^k\right).
$$

Every prefix starts at index zero. Define the complete surplus of $R$ by
$V-\log_2(5\|r\|_\infty3^E)$; when a common lower bound is stated for two
rows it uses the larger of their two evaluated norms. No sign, index, or
denominator discount is implicit in this definition.

Let $D_2$ consist of rational vectors supported in $0,\ldots,2n-1$
satisfying the equations with row indices $0,\ldots,n$; pad with a final
zero. Write $\Lambda'=D_2\cap\mathbb Z^{2n+1}$ and
$S(w_0,\ldots,w_{2n})=(0,w_0,\ldots,w_{2n-1})$ on such vectors.
For a polynomial row define

$$
f_R=\sum_{k=1}^{2n}R_kY^{\Phi(n+1-k)},\qquad
\beta(R)=(R_0,f_R),\qquad
\Delta(R,U)=R_0f_U-U_0f_R.
$$

The omitted $k=0$ term would add the same polynomial multiple of the first
boundary coordinate to the second. This shear leaves every determinant
unchanged and avoids using an extra bit beyond the original local window.

The zero word and Thue--Morse word $\epsilon_j=\operatorname{popcount}(j)
\bmod2$ are unchanged infinite words across all their tested orders.
The center fixture at order $n$ instead has $\epsilon_{8n}=1$ and every
other bit zero. Different center orders are distinct finite fixtures, not
one source tested cofinally.

## Source and consumer

[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 supplies the fixed rational value for a hypothetical increasing-ramp source]].
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies integral pairs, the full height bound, and precision V]]
gives $|A|,|B|\le5\|r\|_\infty3^E$ and
$v_2(BF_2(z)-A)\ge V$.
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies rank two of the full original evaluation map]].
If two independent pairs have surpluses tending to infinity, a fixed
rational $F_2(z)=u/v$ would make both integers $vA-uB$ vanish for all
sufficiently large orders, contradicting independence. This is where the
same original source is indispensable. Finite seeds changing with the
order, rational polynomial rows, or a density statement cannot replace it.

The native-five calculation retains $q=8/25$, homogenization $25^d$, and
the factor $5^E$. Its baseline $120-68\log_2 5$ is already negative.
Multiplier-independent linear algebra supplies no exclusion of the positive
signed-three or quinary cycles. The evidence replays those controls.
