---
name: theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels
desc: |
  Positive moments and a large deviation principle for weighted
  predecessor counts, including first visits from unit sources.
tags: []
sources: []
id: L14051
statement: |
  At each unit root y sum w^J over n-step arrivals for the signed
  shortcut T, with J odd departures. Include at least all first
  visits from sources prime to three. Sample one representative
  of a uniform unit class modulo 3^(n+1). For p>=1 the pth moment
  has nth root tending to max((1+w/3)^p,1+w^p/3). For 0<p<1
  the limit is (1+w/3)^p, w^(pa), then 1+w^p/3 on the intervals
  separated by w*=3a/(1-a) and w*^(1/p), where 0<a<1 solves
  h(a)=a log_2 3 for binary entropy h. The normalized logarithm
  satisfies the large deviation principle (4) and (5) uniformly
  over the choices of representatives and intermediate sets.
  Excluding the lower tail uses the minimum in L14047.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14046, L14047]
created: 2026-12-17T11:34:48Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_proof|_proof]]: Count first visits by suffixes. Combine a rare suffix and a typical prefix for the affine part of the rate.

***

## Weighted inverse levels

Use binary logarithms. On the signed integers put $T(2z)=z$ and $T(2z+1)=3z+2$. Write $J_n(x)$ for the number of odd departures before time $n$. A unit is an integer prime to three. For a unit $y$ put
$$
 P_n(y)=\{x:T^nx=y\},\qquad
 A_n(y)=\{x\in P_n(y):3\nmid x,\ T^ix\ne y\text{ for }0\le i<n\}.
$$
Choose any $A_n(y)\subseteq B_n(y)\subseteq P_n(y)$. Write
$$
 C_{n,j}(y)=\#\{x\in B_n(y):J_n(x)=j\},\qquad
 W_n(y,w)=\sum_{j=0}^n w^j C_{n,j}(y),\qquad w>0.
$$
Superscripts $A$ and $P$ specify the two extreme choices. Draw a uniform unit class modulo $3^{n+1}$ and take any one integer representative $y$ per class. All limits below hold uniformly over these choices and the intermediate sets, which may change with $n$. There is no periodicity assumption on first visits or on $B_n$. The all-even word gives $2^ny\in A_n(y)$ for $n\ge1$, so $W_n\ge1$.

Let $h$ be binary entropy, $L=\log 3$, $f(t)=h(t)-Lt$, and $\alpha$ the unique zero of $f$ in $(0,1)$. Indeed $h(t)/t$ decreases from infinity to zero. Put
$$
 w_*=\frac{3\alpha}{1-\alpha},\qquad
 \tau=\log w,\qquad A=\log(1+w/3),\qquad D(p)=\log(1+w^p/3).
$$

### Statement

For each fixed $p>0$ the limit $\psi(p)=\lim_n n^{-1}\log\mathbb E W_n(y,w)^p$ exists. At $p\ge1$ it is
$$
 \psi(p)=\max\{pA,D(p)\}.                                      \tag{1}
$$
For $0<p<1$ it is
$$
 \psi(p)=
 \begin{cases}
 pA & 0<w\le w_*,\\
 p\alpha\tau & w_*\le w\le w_*^{1/p},\\
 D(p) & w\ge w_*^{1/p}.
 \end{cases}                                                    \tag{2}
$$
At these fractional orders there is also a fixed-count formula. Whenever $0\le j\le n$ and $j/n\to t\in[0,1]$,
$$
 \lim_n n^{-1}\log\mathbb E C_{n,j}^p=\min\{p f(t),f(t)\}.        \tag{3}
$$

Set $X_n=n^{-1}\log W_n$ and
$$
 \mu=\begin{cases}A&w\le w_*,\\ \alpha\tau&w\ge w_*.\end{cases}
$$
If $w\le3/2$, the rate function $I$ is zero at $\mu$ and infinite elsewhere. If $w>3/2$, define
$$
 p_c=
 \begin{cases}
 \text{the unique }p>1\text{ with }D(p)=pA&3/2<w<w_*,\\
 \log w_*/\tau&w\ge w_*,
 \end{cases}
 \qquad
 t_c=\frac{w^{p_c}}{3+w^{p_c}},\qquad x_c=\tau t_c.
$$
Then
$$
 I(x)=
 \begin{cases}
 p_c(x-\mu)&\mu\le x\le x_c,\\
 -f(x/\tau)&x_c\le x\le\tau,\\
 +\infty&\text{otherwise}.
 \end{cases}                                                    \tag{4}
$$
The first interval has positive length exactly when $3/2<w<w_*$. In particular $I(\tau)=L$ for $w>3/2$.

For any closed set $F$ and open set $O$ in $\mathbb R$,
$$
 \limsup_n n^{-1}\log\Pr(X_n\in F)\le-\inf_F I,\qquad
 \liminf_n n^{-1}\log\Pr(X_n\in O)\ge-\inf_O I.                 \tag{5}
$$
Use $\log0=-\infty$. The moments and the matching local bounds at every $x\ge\mu$ use only the ternary power sums. The exclusion of $x<\mu$ in (5) uses the uniform minimum theorem with its finite-place rational Subspace Theorem input.

## Roadmap

The moment and deviation estimates are proved with the stated
inputs. The lower tail uses the uniform minimum in L14047.
