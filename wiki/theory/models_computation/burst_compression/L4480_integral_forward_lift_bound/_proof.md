---
name: theory/models_computation/burst_compression/L4480_integral_forward_lift_bound/_proof
title: "Uniform coefficient height for integral forward elimination: argument"
desc: "The formal unit recurrence has a uniform exponential coefficient bound; its terminal map retains every nonunit constraint."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# Uniform coefficient height for integral forward elimination: argument

***

Write $S$ for the lower shift. The zero-exponent description gives
$B(0)=I+S+\cdots+S^{b-a}$. Its inverse is integral, with entries in
$\{0,1,-1\}$: expand $(I-S)/(I-S^{b-a+1})$ as a finite series in
the nilpotent matrix $S$. This includes $b=a$, when the inverse is $I$.
Writing $B(Y)=\sum B_sY^s$, the unique formal solution is determined by

$$B_0y_\ell=-[Df]_\ell-\sum_{s=1}^{\ell}B_sy_{\ell-s}.$$

It is integral. Truncation changes no coefficient through degree $L$,
so those coefficients of $AR^{[L]}$ vanish. The remaining coefficients
are exactly $\Psi_L(f)$, an integer linear map on the free coefficients.
Uniqueness proves the converse assertion for every exact bounded-degree
relation. No terminal equation is removed by this parametrization.

## Uniform price

Put $\rho=1/16$ and use the norm
$\|y\|_w=\max_j2^{-j}|y_j|$. The inverse of $B_0$ has induced norm
at most two. A diagonal indexed by $h=i-k$ contributes
$2^{a-h}|Y|^{u_h}$. Nonzero $u_h$ are at least one, and for
$|h|\ge2$ they are at least $|h|(|h|-1)/2$. Thus on $|Y|=\rho$,

$$\begin{aligned}
\|B(Y)-B_0\|_w
&\le\frac{27}{4}\rho+
\sum_{m\ge3}(2^m+2^{-m})\rho^{m(m-1)/2}\\
&\le\frac{27}{64}+\frac{65\rho^3}{8(1-2\rho^3)}<\frac7{16}.
\end{aligned}$$

For the first bound sum the possible positive-degree diagonals
$h=\pm1,\pm2$ separately. The tail's consecutive ratios are at most
$2\rho^3$. A Neumann series gives $\|B(Y)^{-1}\|_w<16$ throughout
the closed disc, so the inverse is analytic there.

Give a free coordinate $k$ weight $2^{k+a}$. The same diagonal estimate
bounds $\|D(Y)\|_w<3$: the constant diagonals contribute at most
$1+1/2+1/4=7/4$, and the remaining diagonals less than $7/16$.
Since $k+a\ge0$,
$\|f(Y)\|_w\le H/(1-\rho)=16H/15$. Hence
$\|y(Y)\|_w<64H$. Cauchy's coefficient estimate yields

$$|[Y^\ell]y_j|\le 2^j64H\rho^{-\ell}
\le H2^{4\ell+n+6}.$$

The free coefficients already satisfy the weaker common bound. This
proves the stated price. The argument asserts analyticity only on the
small disc; it does not evaluate this infinite inverse at $8/9$.

## What remains

The estimate bounds the cost of an input $f$; it does not produce a short
input in $\ker\Psi_L$ with a specified tail parity. Taking a free unit
and ignoring $\Psi_L$ is false: the exact Thue-Morse and period-ten
tests have a nonzero coefficient at degree $L+1$. The
[[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/_index|terminal supplier]] states the missing input.

The proof is a polynomial argument and transports to multiplier five
and to signed sources. It uses no positive-integer orbit. Those
restrictions belong to the full integer consumer.
