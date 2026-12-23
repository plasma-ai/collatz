---
name: theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows/_proof
desc: |
  Use two powers to attain the bound on the limiting amplitude.
  At the left edge the ratio of binomial masses determines
  where the original normalization ceases to work.
tags: []
sources:
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, Theorem 1.1"
created: 2026-12-23T00:08:45Z
updated: 2026-12-23T00:08:45Z
---

# theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows/_proof

***

For [[theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows/_index|L14306]]
Use the shifted estimate, count expansion and triangle dichotomy of
[[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_proof|L14304]]
and $G_1\ne0$ from
[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_proof|L14305]].

## Two powers

Let $c=2^a+3^j$ as in the statement, so $q=q(c)=a+2$ for
large $a$. Use $v=a$ in the count expansion. For each fixed
offset $m$, the infinite suffix mean tends to the one at
multiplier one with $v=0$. On every fixed finite prefix
$3^j$ contributes a vanishing angle and the tail is uniform.
The absolute moments allow us to drop $|m|>a^{1/4}$ even after
multiplication by $a$. For the remaining terms the last bit gives
$$
 2A_a(c3^m)=A_{a-1}(3^{j+m})-A_{a-1}(3^{j+m-1})+O(e^{-\gamma a})
$$
for some $\gamma>0$. The shifted estimate and the binomial
difference bound make this $O(1/a)$.

At fixed $m$ expand each term at multiplier one using the
independent count completion with $N=a-2$. Drop lengths
$t>N^{1/4}$ for error $O(N^{-3})$. For every offset $r$ and
count $b$ left in this sum put $u=j+m-r-b$, $L=N-t$.
Uniformly in $|r|,b\le t$, Stirling gives
$$
 a(b_L(u)-b_L(u-1))=a\frac{L+1-2u}{L+1-u}b_L(u)
 \to -4\lambda\sqrt{2/\pi}\exp(-2\lambda^2).
$$
The coefficients have bounded absolute sum and sum to
$G_1+o(1)$. Dominated convergence in the outside sum gives
another $G_1$, proving the formula.

## The critical scale

Let $y=k-n/2$ with $|y|\le Ks$. Then $b_n(k)\gg_K n^{-1/2-2K^2}$.
For $q\le n/10$ put $R=b_{n-q}(k)/b_n(k)$. L14304 gives
$$
 \frac{A_n(c3^k)}{b_n(k)}-G_c
 =(R-1)G_c+O_K\left(\frac{R(1+|y+q/2|)}{nq}+n^{-2}\right).
$$
By factorial cancellation $R=\prod_{i<q}(1-(2y+i)/(n-i))$
with $i$ starting at zero. For $q=O_K(s)$,
$$
 \ln R=-2qy/n-q(q-1)/(2n)+O_K(qs^2/n^2).
$$
Thus $R\to1$ uniformly up to $n^{1/3}$. From there to
$\epsilon s$ with $2K\epsilon<1/3$ use $R/q=o(1)$. For
$K\le1/2$ and all larger $q\le n/10$ the maximum binomial
mass gives $R/q\ll_{K,\epsilon} n^{2K^2}/s=o(1)$.

Let $K>1/2$, $\alpha=2K-d$ and $Q_*=\alpha s+w\ln\ln n/(2d)$.
For $q=O_K(s)$, at the left endpoint $k=\lceil n/2-Ks\rceil$
the maximum has
$$
 \ln(R/q)=(2Kq/s-(q/s)^2/2-1/2)\ln n
             -\tfrac12\ln\ln n-\ln(q/s)+o(1).
$$
The quadratic is bounded above by its tangent
$d(q/s-\alpha)$. This gives $R/q=o(1)$ uniformly for
$\epsilon s\le q\le Q$ when $(Q_*-Q)/w\to+\infty$.
Conversely if $Q\ge Q_*+zw$ on a subsequence for a fixed
real $z$, take $q=\lfloor Q_*+zw\rfloor$ there. At the left
endpoint $R/q\to e^{dz}/\alpha$. Taking $a=q-2$ and
$\lambda=1/2$ gives a nonzero limit of the normalized
difference.

## Multipliers near the modulus

Suppose $K\le1/2$, $H=n-Q-2\theta Ks$ satisfies $H/w\to\infty$
and $n/10\le q\le Q$. Then $G_c\ll 1/n$ and $b_n(k)\gg_K1/n$.
The triangle dichotomy gives $A_n(c3^k)=o(1/n)$ unless a
representation has $W=\nu_2(c3^k-u3^a)\ge n-\ln n$, by
splitting at $W=n/2$. Here $a=n/2+o(n)$ and $|u|=2^{o(n)}$.
The integer $c3^{(k-a)_+}-u3^{(a-k)_+}$ is nonzero by size
and divisible by $2^W$. Since $|c|\le2^{q-1}$,
$a\le n/2-Ks-(H-\ln n)/\theta$.

Set $p=n-\lceil\ln n\rceil-1$. For each remaining suffix count
$t$ the length-$p$ prefix sees exactly $u3^{a-t}$ modulo
$2^{p+1}$. Put $r=q(u)$ and $z=a-t-(p-r)/2$. Then $r=o(n)$,
$z=o(n)$ and $z\le-Ks-H/(2\theta)+r/2$. The shifted estimate
and Stirling bound the absolute normalized prefix by
$$
 O_K\left(n^{2K^2}\exp(-2z^2/n)/r+n^{-2}\right).
$$
If the first term in parentheses stays bounded below then
$r=O(\sqrt n)$, whence substitution gives $\ln r=O(\sqrt{\ln n})$.
Now $r=o(H)$ forces $|z|\ge Ks+H/(3\theta)$, a contradiction.
The suffix masses sum to one.

Finally take $n=3^j-1$, $h=\lfloor\log_2 n\rfloor$ and
$c=(2^{n+1}+1)/3^{j+1}$. Successive cubing gives $(c,6)=1$.
Infinitely often $3^j/2^h>4/3$, since a smaller ratio yields
one at least $3/2$ next and equality is impossible. Then
$4\cdot2^h+1\le3^{j+1}<6\cdot2^h$ so $q(c)=n-h$. At $k=n/2+j+1$
the frequency agrees with $3^{n/2}$ modulo $2^{n+1}$.
Stirling gives $b_n(k)/b_n(n/2)\to1$. Thus the normalized
coefficient tends to $G_1$ while $G_c\to0$.
