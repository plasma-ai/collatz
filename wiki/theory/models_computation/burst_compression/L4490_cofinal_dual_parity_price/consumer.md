---
name: theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price/consumer
title: "A cofinal lower price for the terminal dual parity class: consumer"
desc: "An explicit sufficient arithmetic supplier for binary-ramp exclusion, with the entire original prefix price retained."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A cofinal lower price for the terminal dual parity class: consumer

***

Assume the supplier for one fixed infinite binary word.
[[theory/models_computation/burst_compression/L4489_parity_coset_transference/_index|Parity-coset transference]] gives an odd vector with

$$\|r\|_\infty\le\rho_\psi\le2^{16n^2+b/2-1}
 \le R_n=9^{n^2+1}2^{16n^2}.$$

[[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|The terminal parity theorem]] gives zero first-tail
excess, and hence a nonzero remainder by [[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|the weighted nonvanishing criterion]].

## Entire original prefix

Retain $Q_r(X)=\sum r_kq^{kM}X^k$ and $P_r=[Q_rF]_{\le M}$, with
$M=18n$, $d=2n$, $q=8/9$, $z=128/243$.
A term of $P_r(z)$ indexed by $k,j$, $0\le j\le M-k$, has ternary
denominator exponent $k(2M+5)+j^2+4j+2C_j$. Its maximum is

$$E_*=M^2+4M+d^2+d+2C_{M-d}\le E=328n^2+106n.$$

For fixed $k$ the exponent increases with $j$. Its endpoint increases
with $k$, with increment $2k+2-2\epsilon_{M-k-1}\ge0$.
As $0<q,z<1$, bounding the finite real sums by geometric series gives

$$A=3^EP_r(z),\quad B=3^EQ_r(z)\in\mathbb Z,
 \qquad\max(|A|,|B|)\le5\|r\|_\infty3^E.$$

Indeed the product of the two relevant series is at most
$(1-z)^{-2}<5$. Remaining degrees start at $a=M+n+1$.
The two-adic exponent of an individual remaining term is at least
$3(kM+\binom{a-k}2)+7a$. At the first degree its minimum over
$0\le k\le2n$ is attained at $k=n,n+1$, and later degrees increase it.
Consequently

$$v_2(BF(z)-A)\ge V=540n^2+160n+7.$$

Using $3^{41}<2^{65}$ gives

$$V-\log_2(5R_n3^E)>
 \frac{34}{41}n^2-\frac{330}{41}n+1>n^2/2\quad(n\ge25).$$

If $F(z)=w\in\mathbb Z$ for this same fixed word, $Bw-A$ is a nonzero
ordinary integer. For sufficiently large supplied orders its absolute
value is below $2^V$ and it is divisible by $2^V$, a contradiction.
All prefix and coordinate costs remain. Dividing an evaluated common gcd
$g$ gains $\log_2g-v_2(g)$, not $\log_2g$ alone.

## Scope and controls

This proves only a conditional exclusion of ordinary integer values of
binary-ramp series. For a positive original orbit,
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 supplies the same-source series identity and successor guards]],
with $w=1+b_0$. No collection of changing finite words supplies that input.
There is no asserted converse from this exclusion to the dual supplier.
Its relation in strength to the entire L528 target is unclassified.

The local parity and geometric arguments also work for $q=8/25$.
The complete paid leading coefficient becomes $524-330\log_2 5<0$,
so this budget excludes no multiplier-five source. Reflection to $3x-1$
changes the source to $1-b_0$; native cycles have bounded periodic runs
and lie outside the growing binary-ramp class. Positivity and original
integrality enter through the same-source reduction, not through formal
binary words alone.
