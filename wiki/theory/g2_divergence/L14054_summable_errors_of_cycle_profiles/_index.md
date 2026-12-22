---
name: theory/g2_divergence/L14054_summable_errors_of_cycle_profiles
desc: |
  Approximate every cycle profile by cumulative entrance mass
  with summable error after weighting by the lap slope.
tags: []
sources: []
id: L14054
statement: |
  Use the first-crossing profiles of L14053. At offset
  -N lambda_C+u subtract ln(4/3)/2 times the tilted head
  probability of entry to C by N. Take the absolute supremum
  over phases and 0<=u<P_C lambda_C. The errors times lambda_C
  sum over cycles and N>=0. For n>=20 the harmonic crossing
  mass at (4/3)^floor(n/4) differs by a summable sequence
  from ln(4/3)/2 times the tilted head probability of hitting
  one by floor(n/2). Its positive deficits from ln(4/3)/2
  sum exactly when the head hitting time has finite mean.
  For 0<q<8, weighting by n^(q-1) tests the q-th moment.
  Finiteness for some such q is equivalent to a polynomial
  bound on every individual hitting time. Weighting the
  profile integrals by |s|^(q-1) tests the corresponding
  moment of slope times entry time on cyclic basins.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13889, L14021, L14053]
created: 2026-12-17T12:06:24Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14054_summable_errors_of_cycle_profiles

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_proof|_proof]]: Cut at the first tilted minimum. A single range of arrival dates covers every phase of a lap.

***

## Summing over all cycles

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. For a positive cycle $C$ use its least period $P_C$, odd fraction $r_C$, basin density $p_C$ and slope $\lambda_C=1-r_C\log_2 3$. Put $\gamma_C=P_C\lambda_C$ and $c=\ln(4/3)/2$. Write $F_{C,b}$ for the crossing profile in [[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_proof|L14053, (4)]].

Let $\pi$ be the limiting law of the first state minimizing $2^{i/128}T^i x$. Write $D$ for the states that minimize at date zero on their own path, $D_C$ for those in the basin of $C$ and $\tau_C(z)$ for first entry to $C$. For integers $N\ge0$ define
$$
 A_{C,N}=\sum_{\substack{z\in D_C\\\tau_C(z)\le N}}\pi(z),\qquad
 E_{C,N}=\sup_{\substack{b\bmod P_C\\0\le u<\gamma_C}}
 |F_{C,b}(-N\lambda_C+u)-cA_{C,N}|.
$$
Then with an absolute implied constant,
$$
 \sum_{N\ge0} E_{C,N}\ll\lambda_C^{-1}\sum_{z\in D_C}\frac1z,
 \qquad \sum_C\lambda_C\sum_{N\ge0}E_{C,N}<\infty.              \tag{1}
$$
In particular,
$$
 \sum_C\int_{-\infty}^0\sup_b|F_{C,b}(s)-cp_C|\,ds<\infty
 \iff
 \sum_C\lambda_C\sum_{z\in D_C}\pi(z)\tau_C(z)<\infty.            \tag{2}
$$
Only heads in cyclic basins enter (2).

## A single sequence of levels

Let $J_n$ count odd departures in the first $n$ steps. Put
$$
 W_n(x)=\frac{2^nT^nx}{3^{J_n(x)}x},\qquad
 b_n=\sum_{1\le x\le2^n}\frac1x
   [W_n(x)\le (4/3)^{\lfloor n/4\rfloor}<W_{n+1}(x)] .
$$
Let $h(z)$ be the first hitting time of one, infinite on a miss. Then
$$
 \sum_{n\ge20}|b_n-c\Pr_\pi(h\le\lfloor n/2\rfloor)|<\infty.    \tag{3}
$$
Consequently $b_n$ has finite total variation, $\sum_{n\ge20}(b_n-c)_+<\infty$, and for some real $C_0$ as integers $K\to\infty$,
$$
 \sum_{20\le n<2K}(c-b_n)_+
   =2c\,\mathbb E_\pi\min(h,K)+C_0+o(1).                       \tag{4}
$$
The limit of $b_n$ equals $c$ exactly when every positive integer reaches one. Summability of the deficits is equivalent to $\mathbb E_\pi h<\infty$, which suffices for that conclusion. No bound on this mean is asserted.

## Higher moments

For $0<q<8$ put $a=(q-1)_+$, $\Delta_q(n)=(n+1)^q-n^q$ and
$$
 M(K)=\sum_C\sum_{z\in D_C}\pi(z)\min(K,\lambda_C\tau_C(z))^q,
 \qquad M_h(K)=\mathbb E_\pi[\min(K,h)^q].
$$
For integers $K\ge10$,
$$
 \sum_C\int_0^K t^{q-1}\sup_b|F_{C,b}(-t)-cp_C|\,dt
 =\frac{c}{q} M(K)+O_q((1+M(K))^{a/q}),                       \tag{5}
$$
$$
 \sum_{20\le n<2K}\Delta_q(n)(c-b_n)_+
 =2^q c M_h(K)+O_q((1+M_h(K))^{a/q}).                         \tag{6}
$$
Thus each left side stays bounded exactly when the corresponding untruncated moment is finite. The second test retains misses. In particular
$$
 \exists q\in(0,8):\ \sum_{n\ge20}n^{q-1}(c-b_n)_+<\infty
 \iff
 \exists d>0:\ h(x)\ll x^d\quad\text{for all positive integers }x.
$$
In detail, $\mathbb E_\pi h^q<\infty$ gives $h(x)\ll x^{1/q}$. A bound with exponent $d$ gives finite head moments for every $0<q<\delta/d$, where $\delta=1-H_2(127/(128\log_2 3))$ and $H_2$ is binary entropy.

## Roadmap

The positive moment required for a polynomial hitting-time
bound remains to be established.
