---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/weighted_perturbations
title: "Weighted splitting and exact structural obstructions"
desc: "Binary splitting leaves nonconstant weighted functions; adjacent-minor positivity does not control the full cofactors."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T20:58:32Z
---

# Weighted splitting and exact structural obstructions

***

## Binary splitting

Let $\epsilon_j$ be Thue--Morse, $t_j=(-1)^{\epsilon_j}$ and
$C_j=\sum_{i<j}\epsilon_i$. Then $C_{2h}=h$ and
$C_{2h+1}=h+\epsilon_h$. For p=2^k, k>=1, set

$$\beta=q^{p^2},\quad X_r=q^{p^2/2+pr}z^p,\quad
A_r=\binom r2+C_r,\quad A'_r=\binom r2+r-C_r,\quad
c_r^\pm=z^r(q^{A_r}\pm q^{A'_r})/2.$$

Splitting j=ph+r proves

$$F_\epsilon(z)=\sum_{r=0}^{p-1}
\bigl(c_r^+T_\beta(X_r)+c_r^-B_\beta(X_r)\bigr),$$

where $T_\beta(X)=\sum\beta^{\binom h2}X^h$ and
$B_\beta(X)=\sum t_h\beta^{\binom h2}X^h$.
Exactly the even r have $c_r^-=0$. There are p ordinary and p/2 weighted
evaluations. Distinct arguments have ratios $q^{p(r-s)}$ which are not
integer powers of $\beta$; this alone is not a linear independence theorem.

Replacing each terminal function by 1 gives exactly the original partial
sum through p-1. For any partial sum through N, its reduced denominator is
$3^{E_N}$, where $E_N=N(N-1)+2C_N+5N$: the last numerator summand
is a power of 2 modulo 3. The exact error valuation is
$D_{N+1}$, $D_j=3\binom j2+3C_j+7j$. Thus

$$V-\log_2H\le(3/2-\log_2 3)N^2+O(N)\longrightarrow-\infty.$$

The full-price tests at p=8,16,32,64,128,256,512,1024 have gain lower
bounds 19,18,-9,-201,-1098,-4990,-21116,-86787 respectively. A successful
repair must approximate the nonconstant functions and pay their number and
coefficients, rather than only split the original sum.

## Infinite weighted kernel and the Mahler interface

For $H(q,x)=\sum_{j\ge0}t_jq^{j^2}x^j$, the exact identity is

$$H(q,x)=H(q^4,x^2)-qxH(q^4,q^4x^2).$$

At N=2^k its coefficient subsequences factor as

$$t_{Nh+r}q^{(Nh+r)^2}
=t_hq^{N^2h^2}t_rq^{r^2}(q^{2Nr})^h.$$

The N bases are distinct. A Vandermonde determinant at h=0,...,N-1 proves
these N subsequences rationally linearly independent. The weighted binary
kernel is therefore infinite dimensional; the automatic signs do not give
finite rank after quadratic weighting. Exact modular determinants check
the first widths 2,4,8,16,32.

Nor can either H(8/9,x) or $F_\epsilon(x)$ satisfy a nontrivial ordinary
univariate equation

$$P_0(x)G(x)=\sum_{i=1}^rP_i(x)G(x^{k^i}),
\qquad P_i\in\mathbb Q[x],\ P_0\ne0,\ k\ge2.$$

To see this, put d=ord(P_0) and compare coefficients at n+d. For all
sufficiently large n the right side and the other unscaled terms use only
coefficients of smaller index. Dividing by the leading coefficient and
using the ultrametric inequality gives by induction $|g_n|_3\le AC^n$
for fixed A,C. But H has $|g_n|_3=3^{2n^2}$, and F has
$|g_n|_3=3^{n(n-1)+2C_n}$. This contradiction does not rule out a
multivariate or two-map value theorem. No such theorem is assumed.

## Weak Monge is insufficient

After column scaling, the local matrix in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/local_forms|adaptive
construction]] has entries $q^{e_{i,k}}$ with

$$e_{i,k}=k(n-i)+k+C_{M+i-k}-C_{M+i}.$$

With u=M+i-k, its mixed adjacent difference is

$$e_{i+1,k+1}+e_{i,k}-e_{i+1,k}-e_{i,k+1}
=-1+\epsilon_{u-1}-\epsilon_u\in\{-2,-1,0\}.$$

Adjacent 2-by-2 minors are nonnegative for real 0<q<1. Total positivity
does not follow. An isolated $\epsilon_{M-1}=1$ at n=3 gives exponents

$$\begin{pmatrix}3&5&8\\2&4&5\\1&2&3\end{pmatrix},$$

whose corresponding q-power matrix has determinant
$-q^{10}(1-q)(1-q^2)<0$. At q=8/9 this is exactly
$-18253611008/2541865828329$; all adjacent minors are nonnegative.
The counterexample blocks this shortcut to cofactor control, not every
block-determinant repair.

## Periodic perturbations: a conditional source interface

For $m_j=aj+b+\epsilon_j$ with period p, let r=8/9,
$z=(16/27)r^b$, and $C_t=\sum_{i<t}\epsilon_i$. Direct residue splitting
gives $F=\sum_{t=0}^{p-1}c_tT_\beta(z_t)$, where

$$\beta=r^{ap^2},\quad c_t=z^tr^{a\binom t2+C_t},\quad
z_t=z^pr^{ap(p-1)/2+apt+C_p}.$$

The arguments have no ratio an integer power of $\beta$. In the source's
normalization use $Q=\beta^{-1}$ and $\alpha_t=z_t/\beta$, since
$T_\beta(z_t)=f_Q(\alpha_t)$. The published
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Vaananen--Wallisser
finite-place linear independence statement]] has parameter
$\gamma=1-3/(2\log_2 3)$. Its stated range for p values holds through p=9
and fails at p=10. Exact inequalities $3^{41}<2^{65}$,
$325\cdot65^2<1172^2$, $3^{12}>2^{19}$ and
$401\cdot19^2>379^2$ certify those comparisons. With that published
theorem as an explicit imported premise, independence of 1 and the p
Tschakaloff values excludes these periodic perturbations. This is a
conditional application of the source card's statement, not a new
independent verification of the published proof; the self-contained ramp
and window claims do not depend on it. The decomposition does not apply
unchanged to aperiodic weighted values.
