---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/constant_windows
title: "A deep Gaussian positive control with the complete prefix"
desc: "Constant local windows admit integral cone vectors at a paid deep price, illustrating a mechanism already covered by periodic-window exclusion."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# A deep Gaussian positive control with the complete prefix

***

This is an author-recorded positive control for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|deep-kernel sketch]],
not a new arbitrary-word supplier. Its restricted source class is already
covered by
[[theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_index|L4475's periodic-window exclusion]]:
large constant intervals $[6n,9n)$ contain constant intervals
$[17m,19m)$ with $m=\lfloor2n/5\rfloor$.

Let $n\ge5$ be odd, $M=8n$, $i=(n-1)/2$, $s=n+i$, $D=s+1$,
and suppose the bits on $[6n,9n)$ are constant $c\in\{0,1\}$.
Every earlier prefix bit is arbitrary and retained. Put

$$G_k={s\brack k}_q,\quad
\ell=(c-i)s,\quad u=\max_{0\le k\le s}k(n+c-k),\quad
H=2^{-3\ell}3^{2u},$$

$$r_k=H(-1)^kq^{(c-i)k}G_k\quad(0\le k\le s),\qquad r_D=0.$$

The Gaussian binomial is an integer polynomial in $q$ of degree $k(s-k)$.
The exponents in $q^{(c-i)k}G_k$ range from $(c-i)k$ to $k(n+c-k)$,
all inside $[\ell,u]$. Multiplication by $H$ turns each monomial into
the integer $2^{3(e-\ell)}3^{2(u-e)}$. Thus every $r_k$ is integral.

The Gaussian product identity gives

$$\sum_{k=0}^sr_kq^{k(k+1)/2}Y^k
=H\prod_{a=1-i+c}^{n+c}(1-q^aY).$$

At a local row $h\in[1-i,n]$, the cumulative-word difference is $-ck$.
Its equation is the preceding polynomial evaluated at $Y=q^{-h-c}$,
which is a root. Thus $r$ belongs to the deep kernel.

The coefficients of $G_k$ sum to $\binom sk\le2^s$. A scaled monomial
is at most $9^{u-\ell}$, and $u-\ell\le n^2$. These estimates imply the
convenient uniform bound

$$\|r\|_\infty\le9^{n^2+3n+1}.$$

Also $G_k\le(1-q)^{-k}=9^k$. With $t=q^Mz$ and
$\eta=9q^{M+c-i}z<1/3$ for $n\ge5$,

$$\sum_{k>0}|r_k|t^k\le H\frac{\eta}{1-\eta}<H/2=r_0/2.$$

This is the original real-gap cone condition from L4474. The deep vector
padded to degree $2n$ satisfies its original zero equations and has the
same numerator, so its real-remainder certificate applies unchanged.

By L9940 the full denominator is
$e_i=D(2M+5)+E_{6n}\le60n^2+103n/2+5/2$.
Writing $\lambda=\log_2 3$, the paid margin is bounded below by

$$V-\log_2(5\|r\|_\infty3^{e_i})
\ge(120-62\lambda)n^2+(75-115\lambda/2)n
+7-9\lambda/2-\log_2 5>n^2.$$

The last inequality follows, for instance, from $3^5<2^8$ and
$5^5<2^{12}$ and $n\ge5$. This keeps the complete prefix price and gives
an unbounded saving on cofinal constant windows of one fixed word.

The exact evidence tests $c=0,1$ at $n=5,9,13$ with a nonzero
Thue--Morse prefix; the prefix is not replaced by zeros. It checks kernel
membership, coefficient height, the cone, the real remainder, and the
deep price. The full quinary price fails the corresponding comparison,
as required. This successful structured control does not bridge the
nonunit-content or minimum-conditioned cancellation gaps for arbitrary words.
