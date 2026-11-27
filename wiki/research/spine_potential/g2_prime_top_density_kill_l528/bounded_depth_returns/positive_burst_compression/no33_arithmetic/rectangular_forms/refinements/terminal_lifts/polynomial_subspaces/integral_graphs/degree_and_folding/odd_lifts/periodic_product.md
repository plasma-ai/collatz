---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/periodic_product
title: "The periodic singleton product and its full price"
desc: "A tested wider-support construction, exact pair normalization, and the remaining phase-coupling gap."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:30:00Z
---

# The periodic singleton product and its full price

***

For a periodic word of period $p$ with $a$ ones, put
$b=p(p+1)/2-a$. The local exponent identity is

$$
 u_{h-p}=u_h-ph+b.
$$

Define $(TR)_{k+p}=Y^{-pk}R_k$. Then
$m_i(TR)=Y^{b-pi}m_i(R)$, so

$$
 R=\prod_{i=1}^n(T-Y^{b-pi})e_0
 \tag{P}
$$

annihilates all original gap rows. A common monomial clears negative
powers. Both endpoints remain nonzero, giving exact column span $pn$,
which exceeds the terminal span $2n$ when $p>2$.

At $M=18n$ the unchanged complete-prefix bound is
$E=(324+p^2)n^2+(108-p)n$, while the original guaranteed precision is
$V=540n^2+160n+7$. For $p=10$, $3^{424}>2^{540}$: this bound cannot
pay even the prefix. That failure does not rule out additional arithmetic
saving, so the stronger construction retains the exact vector, original
pair and final whole-pair gcd.

## A strengthened leading estimate

Suppose $p$ is even with $p/2$ ones per period. Expanding (P), the
coordinate at $k=pj$ before monomial clearing is

$$
 (-1)^{n-j}Y^{-p^2j(j-1)/2}
 e_{n-j}(Y^{b-p},\ldots,Y^{b-pn}).
$$

The least monomial occurs at $j=n$. Clearing it gives the exact bounds

$$
 v_Y(R_{pj})=\frac{p(p-1)}2(n^2-j^2)-\frac p2(n-j),
$$

$$
 \deg R_{pj}=\frac{p^2}2(n^2-j^2)-\frac p2(n-j)(n-j+1).
$$

The total coefficient norm costs $O(n)$ bits for fixed $p$.
The last coordinate has constant one. At the first tail row it is the
unique term of smallest two-adic valuation. For $M\ge pn$, every
subsequent original term at each coordinate has strictly larger valuation,
so the entire remainder has that same exact valuation.

Let $x=M/n\ge p$, $\ell=\log_2 3$, and
$\delta=\ell-3/2>0$. After the entire $9^L$ specialization, the
complete prefix denominator has leading exponent $(x^2+p^2)n^2$.
The coordinate degree formula gives a common factor with three-adic
valuation at least $2L-O(n)$ in the whole scaled pair. The linear
error includes the prefix endpoints and the bounded periodic discrepancy
in $C_j-j/2$. The real bound after this
cancellation uses the minimum of
$v_Y(R_{pj})+pjM$, which has leading coefficient $p(p-1)/2$;
concavity puts its minimum at an endpoint, and $x\ge p$ selects
$j=0$. Thus the sufficient pair-height coefficient is

$$
 \ell(x^2+p^2)-\delta p(p-1).
$$

The exact first-tail precision has leading coefficient
$3x^2/2+3x+3(p-1)^2/2$. Subtraction yields the sufficient margin

$$
 -\delta x^2+3x-(3+\delta)p+3/2.
 \tag{M}
$$

For $p=10$, the integer inequality $3^{50}>2^{79}$ gives
$\delta>2/25$. Maximizing the resulting quadratic over all real $x$
bounds (M) above by

$$
 225/8-154/5+3/2=-47/40<0.
$$

This is failure of the displayed strengthened estimate. It does not
exclude further savings from a larger whole-pair gcd or other arithmetic
cancellation.

## Exact original-pair tests

For $(1010010101)^\infty$ the evidence reconstructs
$Q_r(X)=\sum_k r_kq^{kM}X^k$ and $P_r=[Q_rF]_{\le M}$, evaluates
both at $z=128/243$ as exact rationals, clears their full common
denominator, and only then divides their whole-pair gcd. The exact
remainder valuation is reduced by the two-adic valuation of that gcd.

| $n$ | polynomial degree | normalized pair-height bits | normalized exact remainder valuation | valuation minus height bits |
|---|---:|---:|---:|---:|
| 6 | 1600 | 19985 | 20011 | 26 |
| 12 | 6490 | 78073 | 77923 | -150 |
| 18 | 14640 | 174276 | 173746 | -530 |
| 30 | 40770 | 480998 | 479110 | -1888 |

The $n=6$ arithmetic repair improves the finite test to positive margin;
the other three exact normalized pairs do not pay. Neither finite success
nor finite failure is a cofinal result. The original polynomial residual
retains phase coupling that (P) discards, and its two strict finite odd
inputs are a separate construction. A uniform quantitative phase-coupled
argument remains open. Native control cycles are outside these growing
ramps, and none is excluded by (P).
