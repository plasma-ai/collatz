---
name: theory/g1_tower/L3665_proportional_gap_input_height/_proof
desc: The cleared rational-image input matrix has an explicit quadratic norm budget, conditional
  on escaping coefficients. Proof and scope.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3665_proportional_gap_input_height/_proof

***

Use the power-basis norm $\|\sum_e f_et^e\|_t=\sum_e|f_e|2^{e/20}$.
It is submultiplicative, since reducing $t^{20}$ multiplies by $2$,
exactly preserving the weights. For odd $a\ge3$, the positive real
values satisfy $0<r,z_0,z_1<1$. Every coefficient $H_i$ has terms of
one sign, so its weighted norm is its absolute real value. In particular

$$|H_0|=r^{-(2hm+h(h+1))}(z_0z_1)^{-h}. \tag{1}$$

Dividing the elementary symmetric formula for $H_i$ by $H_0$ gives

$$|H_i|/|H_0|\le {N\choose i}(z_1r^{m+1})^i.$$

For $j\le\ell$, the extra twist relative to the $i=0$ term is
$r^{-i(i+2j+1)/2}$. Since $i+2j+1\le N+2\ell+1$, summing yields

$$
\sum_i\|H_i r^{-(i+j)(i+j+1)/2}\|_t
\le |H_0|r^{-j(j+1)/2}
 (1+z_1r^{m+1-(N+2\ell+1)/2})^N. \tag{2}
$$

With $m=5h+2\ell$ and fixed $\ell$, the final factor has bounded
logarithm. The partial theta sums in $B_s$ are uniformly bounded by
the convergent positive real series, and the fixed factors in $C$
and the projection cost constants depending on $a$. Thus (2) bounds
all uncleared matrix coordinates by $|H_0|$ times a factor whose
logarithm is $O_{a,\ell}(h)$.

L3663's exact denominator contributes

$$d=\frac{143}{10}h^2+O_\ell(h),\qquad
b_0\log_2a=\frac52\log_2(a)h^2+O_{a,\ell}(h).$$

Equation (1) contributes
$11(\log_2(a)-13/10)h^2+O_{a,\ell}(h)$. Their sum is
$(27/2)\log_2(a)h^2+O_{a,\ell}(h)$, the asserted complete input bound.
Substitution in L3663's lower value formula gives
$K=(221/10)h^2+O_\ell(h)$.
At $a=3$, $\delta=22.1-13.5\log_2(3)>0.703$; the elementary bound
$3^{13500}<2^{21397}$ suffices. At $a=5$ this budget is negative.

An integral coefficient vector of norm at most
$2^{(\delta-\epsilon)h^2}$ therefore has output norm at most
$2^{K-\epsilon h^2+O(h)}$. Complete primitive division improves the
certified margin by the logarithm of its odd content. Provided an
integer nonvanishing certificate is retained, L3662 then contradicts
one fixed positive integer $M=\rho$. Two independent affine outputs
with those bounds also suffice, since at least one is nonzero at $M$.
This is a conditional supplier, not its existence proof.

## Why increasing the homogeneous dimension does not close the gap

Clearing only the rationality equations uses input height at most
$11\log_2(a)h^2+O_\ell(h)$: the odd denominator from $C$ is unnecessary.
Box-pigeonhole for nineteen equations and $20(\ell+1)$ integer unknowns
therefore gives some nonzero coefficient vector of log-height at most

$$\frac{209\log_2(a)}{20\ell+1}h^2+O_\ell(h).$$

At $a=3$, $\ell=24$ would fit the positive budget if that vector escaped
in the output. But the explicit relations of
[[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 supply nonzero integral solutions with zero output and only linear height]].
The homogeneous count cannot distinguish them from useful directions.
The missing estimate concerns the image after those source relations,
not the existence of a short rationality-kernel vector.
