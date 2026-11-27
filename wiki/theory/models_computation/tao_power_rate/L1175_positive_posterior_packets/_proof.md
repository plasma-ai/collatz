---
name: theory/models_computation/tao_power_rate/L1175_positive_posterior_packets/_proof
title: "Positive packets with the actual joint posterior"
desc: "A bounded dyadic packet is almost invariant under every fixed geometric head while preserving the actual lower-residue and size marginal."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# Positive packets with the actual joint posterior

***

This proves
[[theory/models_computation/tao_power_rate/L1175_positive_posterior_packets/_index|the positive-packet obstruction]]
at author standing. Throughout, $m\geq1$ and $0<\varepsilon<1/2$ are
fixed while $k$ tends to infinity.

## 1. Probability and posterior preservation

Set $M=L=\lfloor k/4\rfloor$ and

$$g_k(y)=L^{-1}\sum_{s=M}^{M+L-1}\cos(2\pi2^s y/3^k).$$

For sufficiently large $k$, $L\geq1$. Every frequency is prime to three,
so $g_k$ has zero mean on every fiber over level $k-1$.
Also $|g_k|\leq1$. For
$\Lambda_k=P_{k-1,k}\nu_k$, define

$$\rho_k(y,h)=\Lambda_k(y,h)(1+\varepsilon g_k(y)). \tag{1}$$

It is a probability, positive on the support of $\Lambda_k$, with
$P\rho_k=\Lambda_k=P\nu_k$ separately for each height.

An independent geometric head $w$ of length $m$ acts by

$$(y,h)\longmapsto
 (S_wy,h+A_w),\qquad S_wy=Y_w+3^m2^{-A_w}y\pmod{3^{k+m}}.$$

The lower output residue depends only on the lower tail residue.
Thus the head posterior given the output lower residue and total
height is unchanged by (1): it is the posterior for the actual
input $\nu_k$. Moreover finest projection commutes with the head
operator, so

$$T_m\Lambda_k=P_{k+m-1,k+m}\nu_{k+m}. \tag{2}$$

## 2. Packet norms under the actual lower law

Marginalizing $\Lambda_k$ over height gives
$\lambda_k=P_{k-1,k}\mu_k$. A primitive character has expectation zero
under $\lambda_k$. A nonzero character of frequency $b$ with
$v_3(b)=v\geq1$ reduces to an actual primitive Syracuse coefficient
at conductor $k-v$.

For distinct nonnegative exponents $s,t=O(k)$, the elementary
valuation formulas for $2^{|s-t|}-1$ and $2^{|s-t|}+1$ show that

$$v_3(2^s\pm2^t)\leq1+\log_3(Ck) \tag{3}$$

whenever the integer on the left is nonzero. For example,
$v_3(2^{2u}-1)=1+v_3(u)$ and
$v_3(2^{2u+1}+1)=1+v_3(2u+1)$; the other parities have valuation
zero. The case $s=t$ in a sum also has valuation zero.
For large $k$ these nonzero frequencies do not vanish modulo $3^k$.

The superpolynomial primitive bound in
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174]]
therefore bounds every nonconstant cross term by $O_A(k^{-A})$.
Expanding the packet square yields

$$\mathbb E_{\lambda_k}g_k^2=\frac1{2L}+O_A(k^{-A}). \tag{4}$$

The same almost-orthogonality applies to all the exponent ranges below,
uniformly in the retained head. Under Haar measure these statements
are exact orthogonality and require no source estimate.

## 3. A common output approximation

Put $n=k+m$ and define

$$G_n(x)=L^{-1}\sum_{s=M}^{M+L-1}\cos(2\pi2^s x/3^n).$$

Retain for the moment heads of height $a=A_w\leq H=\lfloor k/8\rfloor$.
Since $s\geq M\geq a$ for large $k$, all dyadic denominators clear in
the following exact character identity:

$$G_n(S_wy)=L^{-1}\sum_{s=M}^{M+L-1}
 \cos\left(2\pi2^{s-a}y/3^k+2\pi2^sY_w/3^n\right). \tag{5}$$

The real representative of the head satisfies $0<Y_w\leq3^m$.
Since $s<k/2$, the extra phases in (5) are exponentially small in $k$.
After dropping them, the input packet and the pulled-back packet have
the same coefficients except at the endpoints of two exponent
intervals shifted by $a$. There are at most $2a$ remaining terms.
Equation (3) and (4) consequently give

$$\mathbb E_{\lambda_k}|g_k-G_n\circ S_w|^2
 \leq C a/L^2+C_Ak^{-A}+Ce^{-ck}. \tag{6}$$

All heights are accounted for: the omitted head probability is

$$\Pr(A_w>H)\leq C_m H^{m-1}2^{-H}\leq C_me^{-c_mk},$$

while the squared difference is at most four there.
As $\mathbb EA_w=2m$, averaging (6) over every actual head gives

$$\mathbb E_{w,(y,h)\sim\Lambda_k}
 |g_k(y)-G_n(S_wy)|^2
 \leq C_mL^{-2}+C_Ak^{-A}+C_me^{-c_mk}. \tag{7}$$

Size does not occur in this estimate: summing it out gives exactly
the lower marginal $\lambda_k$ used above.

## 4. Entropy loss and the obstruction

Write $F(t)=t\log t$. On $[1-\varepsilon,1+\varepsilon]$,

$$\frac1{1+\varepsilon}\leq F''(t)\leq\frac1{1-\varepsilon}.$$

Since $\mathbb E_{\Lambda_k}g_k=0$, Taylor's integral formula and (4)
show that the input relative entropy is of order $\varepsilon^2/L$.

Under the reference joint law of a head and a $\Lambda_k$ tail, the
output density ratio is
$1+\varepsilon\mathbb E[g_k(y)\mid x,h']$.
Its entropy deficit from the input is the Jensen gap for $F$.
The upper Hessian bound makes this at most

$$\frac{\varepsilon^2}{2(1-\varepsilon)}
  \mathbb E\operatorname{Var}(g_k(y)\mid x,h').$$

Conditional variance is at most the mean squared error of any
output-measurable predictor; choose $G_n(x)$ and apply (7).
With $A>3$, division by the input entropy yields

$$1-O_m(k^{-1})
 \leq\frac{D_{\rm KL}(T_m\rho_k\Vert T_m\Lambda_k)}
           {D_{\rm KL}(\rho_k\Vert\Lambda_k)}
 \leq1. \tag{8}$$

The upper bound is data processing. This proves the claimed limit.
All conditioning includes exact size, so preserving that variable does
not repair a generic positive-field contraction.

For the size-marginal version take
$\rho_k(y)=\lambda_k(y)(1+\varepsilon g_k(y))$ and repeat the same
argument. For the Haar version replace $\lambda_k$ by Haar and use
exact orthogonality. The actual-joint perturbations are even close to
the actual law:

$$\|\rho_k-\nu_k\|_1
 \leq\varepsilon(\mathbb E_{\lambda_k}g_k^2)^{1/2}
       +\|\Lambda_k-\nu_k\|_1=O(k^{-1/2}),$$

using L1174 for the last term. Thus a fixed total-variation
neighborhood of the actual law is not a sufficient extra hypothesis.

The starting exponent can also be $M=k$, with $L=\lfloor k/4\rfloor$:
the largest exponent remains below $(\log_2 3-\eta)k$ for a fixed
$\eta>0$, and the same phase and valuation estimates apply.

No claim is made that the perturbed fine field is reached by the original
word process. Controlling that actual field, including any cost of
forming these packets, remains an open repair. Offset negation merely
conjugates characters. The packet construction makes no assertion about
a positive-integer orbit.
