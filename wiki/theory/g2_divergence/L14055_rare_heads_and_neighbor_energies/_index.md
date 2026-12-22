---
name: theory/g2_divergence/L14055_rare_heads_and_neighbor_energies
desc: |
  A count gap keeps rare head events visible on unequal
  neighbor pairs. Spatial energy has a first difference law.
tags: []
sources: []
id: L14055
statement: |
  On a full octave 2^k<=n<2^(k+1) keep T^k n unequal to
  T^k(n+1). For either parity of n and any mark between
  zero and one on the first tilted minimum of n, of limiting
  head mass m>=exp(-c k), the retained mean is at least
  c' sqrt(ln(8/m)/k) m^C. Some power saving over k^(-1/2)
  for the retained probability of missing one through 5k
  steps is equivalent to a polynomial individual hitting
  bound. Exponential saving tests a logarithmic bound.
  For the stopped square sum J_h some power saving over
  sqrt(h) also tests a polynomial bound. The reciprocal
  spatial energy E_h of truncated hitting fractions is at
  least of order h^(-1/2). Its scaled first difference
  agrees up to o(1) with a weighted sum of permanent
  hit/miss edges. No positivity of that sum is assumed.
  A dyadic midpoint identity gives a summable correction.
  Its limit is positive exactly on failure of convergence.
  The finite excess bounds every truncated hitting time.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13814, L13822, L13875, L14021]
created: 2026-12-17T12:34:15Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14055_rare_heads_and_neighbor_energies

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_proof|_proof]]: Stop at a large count gap before marking the head.
Compare the two clocks and difference the unscaled square.

***

## A rare event on the left path

Use $T(2x)=x$, $T(2x+1)=3x+2$, $L=\log_2 3$, $\nu=1-L/2$. Let $\tau$ be the first time at one, infinite on a miss. Let $P(n)$ be the first site minimizing $2^{i/128}T^i n$, with limiting law $\pi$ from L13778. Write $\mathbb E_k,\Pr_k$ for uniform sampling of $2^k\le n<2^{k+1}$ and put $I_k=[T^kn\ne T^k(n+1)]$. For either $b=0,1$ write $B_b=[n\equiv b\bmod2]$, keeping the full octave normalization.

There exist absolute constants $\kappa,c>0$ and $C>1$ such that for every sufficiently large $k$ and $0\le f\le1$ on the heads with $\mu=\pi(f)\ge e^{-\kappa k}$,
$$
 \frac{c}{\sqrt k}\sqrt{\ln(8/\mu)}\,\mu^C
 \le \mathbb E_k B_b I_k f(P(n)) \ll \frac{\mu}{\sqrt k}.        \tag{1}
$$
The mark may vary with $k$. Set $U_k(b)=\sqrt k\,\Pr_k(B_b I_k=1,\ \tau(n)>5k)$. Then
$$
 \begin{aligned}
 U_k(b)\ll k^{-\eta}\text{ for some }\eta>0
 &\iff \tau(x)\ll x^d\text{ for some }d>0,\\
 U_k(b)\ll\exp(-c_1 k^r)\text{ for some }c_1>0
 &\iff \tau(x)\ll(\ln(2x))^{1/r}\quad (0<r\le1).
 \end{aligned}                                                  \tag{2}
$$
Each individual bound is for all positive integers. At the qualitative level $\liminf_k U_k(b)=0$ exactly when every start hits.

## Two finite energies

For $a=\min(m,\tau(y))$ write $V_m(y)=a+\nu^{-1}\log_2(T^a y/y)$. For integers $h\ge1$ set
$$
 J_h=h^{-2}\sum_{0\le k<h}\mathbb E_k I_k
   \left(V_{h-k}(T^kn)^2+V_{h-k}(T^k(n+1))^2\right),\qquad
 E_h=\sum_{n\ge1}\frac{(\min(h,\tau(n))-\min(h,\tau(n+1)))^2}{nh^2}.
$$
Let $J_h^+(b)$ retain only $h/40\le k\le h/20$, multiply by $B_b$, and use only the squared positive part of the left term. Then
$$
 h^{-1/2}\ll E_h\ll h^{-1/2}+J_h,\qquad
 J_h\ll h^{-1/2}+\sqrt h\,\mathbb E_\pi\min(1,\tau/h)^2.         \tag{3}
$$
The lower bound for $E_h$ holds even on those same octaves and either one parity. For either $J=J_h$ or $J=J_h^+(b)$,
$$
 J\ll h^{1/2-\eta}\text{ for some }\eta>0
 \iff \tau(x)\ll x^d\text{ for some }d>0.                       \tag{4}
$$
Under full convergence $J=o(\sqrt h)$. Any miss forces $J\asymp\sqrt h$.

There is also a test using just one octave. Let
$S_{h,k}(b)=\mathbb E_k B_b I_k(V_{h-k}(T^kn)_+)^2$.
For $k\to\infty$ and $R=\lfloor h-k/\nu\rfloor$ with
$R/\sqrt k\to\infty$, the quantity $\sqrt k\,S_{h,k}(b)/R^2$
tends to zero under full convergence and stays bounded above
and bounded away from zero on any miss. In particular $h=5k$
works.

## The spatial first difference

Put $a_k=\sum_{2^k\le n<2^{k+1}}|[\tau(n)<\infty]-[\tau(n+1)<\infty]|/n$, $x_k=k/(\nu h)$ and $A(K)=\sum_{k<K}a_k$. Then
$$
 \begin{aligned}
 E_h&=\sum_k a_k(1-x_k)_+^2+o(\sqrt h),\\
 \sqrt h(E_{h+1}-E_h)&=\frac2{\sqrt h}\sum_k a_k x_k(1-x_k)_++o(1).
 \end{aligned}                                                  \tag{5}
$$
If $A(K)/\sqrt K\to D$ then $E_h/\sqrt h\to (8/15)\sqrt\nu\,D$ and $\sqrt h(E_{h+1}-E_h)\to(4/15)\sqrt\nu\,D$. Even a positive lower limit of $A(K)/\sqrt K$ forces eventual strict increase. The estimates for one path on surviving pairs do not supply such a lower limit for actual disagreements of eventual labels.

## A finite bound from the midpoint excess

Write $u_h(x)=\min(h,\tau(x))/h$ and put
$$
 M_h=\sum_{n\ge1}\frac{(u_h(3n+2)-(u_h(n)+u_h(n+1))/2)^2}{n},
 \qquad \mathcal B_h=M_h-3E_h/4+h^{-2}.
$$
Then $\mathcal B_h\ge0$ and for $\Phi(x)=4(x-1)^2/3+2(x-1)$,
$$
 u_h(x)\le\frac{\lceil\log_2 x\rceil}{h}+\sqrt{\Phi(x)\mathcal B_h}.      \tag{6}
$$
The limit of $\mathcal B_h$ is the sum of $1/(2n(2n+1))$ over $n\ge1$
where exactly one of $2n+1,2n+2$ ever hits one. It vanishes
exactly under full convergence. A power saving $\mathcal B_h\ll h^{-\delta}$
for some $\delta>0$ at all large dates is equivalent to a polynomial
bound for individual hitting times.

## Roadmap

The limit test leaves its vanishing open. A power rate would
also control individual hitting times.
