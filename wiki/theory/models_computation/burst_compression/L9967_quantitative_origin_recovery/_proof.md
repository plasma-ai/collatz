---
name: theory/models_computation/burst_compression/L9967_quantitative_origin_recovery/_proof
title: "Degree-preserving integral origin recovery with a product-height bound: proof"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Degree-preserving integral origin recovery with a product-height bound: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]]. Put $b_0=\max\{h\in\{0,1\}:\Phi(h)=0\}$ and
$J=\{1-b_0,\ldots,n-b_0\}$. The constant matrix of $T_J$ is
upper triangular with diagonal one. Its formal inverse is integral.
Let $J^c$ be its $r$ complementary columns. A formal kernel row is
uniquely and integrally determined by these free coordinates.

Put $B=R[:,J^c]$, $p=\det B\ne0$, $h=\operatorname{ord}_Yp$, and
$A=\operatorname{adj}B$. The chart is injective over $\mathbb Q(Y)$,
so $h\le rD$. The free coordinates of $AR$ are $pI_r$. By the integral
formal chart, every coordinate of $AR$ vanishes through order $h-1$.
Let $A_{\le h}$ retain only orders zero through $h$ of every cofactor.
Then $A_{\le h}R$ agrees with $AR$ through order $h$, and

$$G=Y^{-h}A_{\le h}R$$

is exact componentwise division in $\mathbb Z[Y]$. Its numerator has
degree at most $D+h$, so each row of $G$ has degree at most $D$.
It remains in the exact kernel because the numerator does and the
coefficient ring has no zero divisors. The free constant matrix is
$p_hI_r$, where $p_h=[Y^h]p\ne0$, proving rank $r$ at the origin.

The cofactor multiplying input row $j$ has coefficient bound

$$ (r-1)!(D+1)^{r-2}\prod_{i\ne j}H_i.$$

In each coefficient of its truncated product with $R_j$ there are at
most $\min(h+1,D+1)$ summands. Summing over $j$ and shifting by $Y^h$
therefore gives

$$
H(G_i)\le r!\min(h+1,D+1)(D+1)^{r-2}\prod_jH_j
\le r!(D+1)^{r-1}\prod_jH_j.
$$

[[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944 supplies the conditional O(n log n) logarithmic product-height bound]]
under a quadratic degree surplus. The factorial and degree factors here
have logarithm $O(n\log n)$ too. If the resulting cutoff is
$D=\kappa n^2+O(n)$ with

$$\kappa<\frac{120-68\log_2 3}{\log_2 9}=3.855785214\ldots,$$

the bound $\|9^dG_i(q)\|_\infty\le(D+1)9^DH(G_i)$ pays every
nonzero evaluated row cofinally. It does not assert that any specified
row is nonzero there.

At $q$, the operation is rational matrix multiplication by
$q^{-h}A_{\le h}(q)$. Its span can shrink and cannot increase.
Adjoining the old rows preserves exactly the old evaluated span with at
most $2r$ rows and the same stated bound. When $h=0$, keeping the original
rows already accomplishes origin independence; cofactor canonicalization
can have an unnecessary cost.

## Proper modules and the required point

The operation divides by $Y^h$ and need not preserve additional coefficient
equations. In the exact center-six dimension-60 module the full constant
image has rank five, while the containing dimension-66 kernel has rank
seven. Applied to its seven selected input rows, this construction has
$h=6$, $p_h=4$, degree at most 33, and complete surplus greater than 342.
Three outputs have the following nonzero images under the six retained
quotient equations:

```
(-4, 0, 0, 0, 0, 0)
(-162, 39, -4, 16, 46, -39)
(4, 0, 0, 0, 0, 0)
```

The other four have zero image. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] recomputes every image.
Thus the proper-module qualification is essential.
[[theory/models_computation/burst_compression/L9968_primitive_origin_rank_implies_point_rank/_index|The primitive masked family separately refutes origin rank as a guarantee at the original point]].
