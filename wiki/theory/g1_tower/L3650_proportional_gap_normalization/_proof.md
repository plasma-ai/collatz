---
name: theory/g1_tower/L3650_proportional_gap_normalization/_proof
desc: Derivation of the fixed dyadic bank, period clocks, source operator and tail expansion.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3650_proportional_gap_normalization/_proof

***

Use the chart $y=(a-2)x+\eta=2^d m$. An odd shortcut step
$x\mapsto(ax+\eta)/2$ sends $y$ to $qy$, while an even step
sends it to $(y+\eta)/2$. In particular the $5x+1$ chart requires
$2^d m\equiv\eta\pmod3$. Composing $d_i$ odd steps and $g_i$
even steps gives the reset equation

$$
2^{g_i+d_{i+1}}m_{i+1}=a^{d_i}m_i+\eta(2^{g_i}-1),
\qquad y_{i+1}=q^{d_i}2^{-g_i}y_i+\eta(1-2^{-g_i}).
$$

Thus $M=m_0$ and $y_0=2^{10}M$; replacing the bank by a later bank
would change the problem. Write $y_i=A_iM+B_i$. Iteration gives
$A_i=2^{10}a^{S_i}2^{-R_i}$.

Set $z_i=2^{G_i}q^{-S_i}y_i$. Then

$$
z_{i+1}-z_i=\eta(2^{g_i}-1)2^{G_i}q^{-S_{i+1}}.
$$

The valuations of these increments tend to infinity. On a realizing
integer orbit $y_i$ is integral, so $v_2(z_i)\ge R_i\to\infty$.
Telescoping therefore forces

$$
M=\rho=-\eta2^{-10}\sum_{i\ge0}(2^{g_i}-1)2^{G_i}q^{-S_{i+1}}
\quad\text{in }\mathbb Q_2.
$$

The first summand has bank valuation zero and all later summands have
positive valuation, so $\rho$ is an odd dyadic integer. This is a
necessary same-bank condition. It does not replace a positive integer
by a sequence of finite realizers or by a real series value.

For all integer indices, extend the clocks by

$$
G_{10b+s}=15b^2+(36+3s)b+G_s,\qquad
(G_0,\ldots,G_9)=(0,4,8,12,17,22,27,33,39,45).
$$

This follows by summing $g_{i+10}=g_i+3$. In particular

$$
S_{i+10j}=S_i+S_{10j}+10ij,\qquad
G_{i+10j}=G_i+G_{10j}+3ij.
$$

Negative indices are a formal recurrence extension, not negative-time
integer orbit states.

## Ten-step source

Unrolling ten resets gives $y_m=h_my_{m-10}+u_m$, where
$h_m=q^{10m+45}2^{-3m-21}$. Put

$$
C_e(m)=\prod_{t=m-e}^{m-1}q^{10+t}2^{-g_t},\qquad
u_m=\eta\sum_{e=0}^9 C_e(m)(1-2^{-g_{m-1-e}}).
$$

The empty product is one. Under $m\mapsto m+10$, the first part of
the $e$th summand scales by $\nu^e$, and its second part by
$\nu^e/8$, where $\nu=q^{10}/8$. Every coefficient is nonzero.
These twenty ratios have distinct valuations $-13e$ and $-13e-3$,
so their exponential sequences are linearly independent in each phase.
Consequently

$$
F_0(B)u=0,\qquad
F_0(B)=\prod_{e=0}^9(1-\nu^eB)(1-\nu^eB/8).
$$

This proves rank twenty for the displayed source presentation only.
The one-row identity supplies additional structure:

$$
y_{i+1+10j}=h_i^*\nu^j y_{i+10j}+\eta-\eta2^{-g_i}8^{-j},
\qquad h_i^*=q^{10+i}2^{-g_i}.
$$

## Tail nodes

The compatible-bank tail and the bilinear clock identities give

$$
y_{i+10j}(\rho)=-\eta\sum_{k\ge1}A_i(k)\alpha_k^j
                 +\eta\sum_{k\ge0}B_i(k)\beta_k^j,
$$

where

$$
\begin{aligned}
\mu&=\nu^{-1},& \alpha_k&=\mu^k,& \beta_k&=\mu^kq^{-10},\\
A_i(k)&=2^{G_{i+k}-G_i}q^{-(S_{i+k}-S_i)},&&&
B_i(k)&=2^{G_{i+k}-G_i}q^{-(S_{i+k+1}-S_i)}.
\end{aligned}
$$

All sums converge dyadically. Ordered by increasing valuation the nodes
are $\beta_0,\alpha_1,\beta_1,\alpha_2,\ldots$, with
$\theta_{2k-2}=13k-3$ and $\theta_{2k-1}=13k$.
This expansion is the input to the rectangular value calculation.

## Controls and verification

Changing $\eta$ changes $\rho$ to $-\rho$ and substitutes $-M$ in
the polynomial family, up to a sign. The constant reset charts
$(a,\eta,d,g,M)=(3,-1,2,1,1)$ and $(5,1,2,3,1)$ have $y_i=4$
at every reset and are respectively the shortcut cycles
$5\to7\to10\to5$ and $1\to3\to8\to4\to2\to1$.
Their mixed determinants vanish at their cyclic bank. They do not have
the unbounded depths of this claim.

The proof is author-recorded. The research evidence checks exact
specializations; it supplies no independent review or general Collatz
conclusion.
