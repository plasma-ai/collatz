---
name: theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines
desc: |
  Two deadlines for first contact with a smaller start give the
  same exponent as survival to the later rescaled deadline.
  A high residue estimate for partially specified words gives
  an upper exponent of 0.92491131... for infinite stopping time
  in every interval.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14538
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, binary logs,
  theta=log 3, lambda=1/theta, d=47/142,
  eta=1+lambda log lambda+(1-lambda)log(1-lambda).
  (1) A visit of x is shared if any positive integer below x
  reaches that value at any time. Let H be the time of the first
  shared visit, B the index of the first shared odd visit among
  all odd visits of x (including repeats, indexed from zero),
  and D the first positive time
  with T^D x<x. Use infinity for absence. Put L=log X.
  For integers u,v>=0 with N=max(u,theta v)<=(142/95)L,
  the log count of 1<x<=X with H>u and B>v is L-eta N+o(L)
  uniformly as X tends to infinity. For each fixed delta>0 all
  but a fraction O_delta(X^(-c_delta)) of these starts have
  H,theta B,D finite and within delta L of N, for some c_delta>0.
  (2) Fix c>=0 and a positive integer s. Take integers x_0>=1,
  m>=1, 0<=K<=cm and ell>=1. In a word of length n=m+ell
  let M>=1 free positions form a union of at most s intervals,
  and prescribe all other bits. Give the free letters independent
  bias p in [1/2,lambda]. Take the unique 0<=v<2^n for which
  the parity word of x_0+3^K v starts with this word.
  Put t=lambda(1-lambda)/(lambda^2+(1-lambda)^2) and
  Phi(b)=(sqrt(t-d)-sqrt(t-b))^2/d. For d<=b<=2/5, ell<=bM the
  probability of any prescribed value of floor(v/2^m) is at most
  2^(-ell+M Phi(b)+o(m)) uniformly as m tends to infinity.
  (3) Fix c>=0. For x_0>=1, 0<=K<=cm as in (2), let A count
  0<=u<2^m with D(x_0+3^K u)>floor(m/(1-b)). Uniformly for
  d<=b<=2/5, log max(A,1)<=(1-(eta-Phi(b))/(1-b))m+o(m).
  Let nu be the positive root of
  d(1-t)nu^2+(1-d(1+eta))nu-eta=0. Uniformly for z>=0,
  the number of z<x<=z+X with D(x)=infinity is at most
  X^(1-nu+o(1)) and 0.92491131<1-nu<0.92491132. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14501]
created: 2026-12-24T06:23:03Z
updated: 2026-12-24T06:40:49Z
---

# theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_proof|_proof]]: Choose the blocks to change from base three to base two by
their excess of ones. Use the resulting bound both to exclude
early arrivals and to optimize the deadline for survival.

***

Write $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
Take binary logs. Set $\theta=\log 3$, $\lambda=1/\theta$,
$\eta=1-H_2(\lambda)$ and $d_*=47/142$, where $H_2$ denotes
binary entropy. Assume the finite-place rational Subspace
Theorem at $\infty,2,3$ as in
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501]].

## First contact

A visit of $x$ is shared when its value belongs to an orbit
starting at a smaller positive integer. The smaller start may
take any number of steps. Let $H(x)$ be the time of the first
shared visit. Number all visits to odd integers from zero,
including repeats. Let $B(x)$ be the index of the first shared
visit in this list. Let $D(x)$ be the first time strictly below
$x$. Count time from zero and use infinity for absence.

For real $X$ tending to infinity put $L=\log X$ and $N=\max(u,\theta v)$ for integers $u,v\ge0$.
Uniformly for $0\le N\le(142/95)L$,

$$
  \log\#\{1<x\le X:H(x)>u,\ B(x)>v\}=L-\eta N+o(L).
$$

For any $\delta>0$, apart from a fraction $O_\delta(X^{-c_\delta})$
of the indicated set, all three quantities $H,\theta B,D$ are
finite and within $\delta L$ of $N$, for some $c_\delta>0$.

The two deadlines in
[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526]]
start at $N=L$. The count here includes earlier deadlines.
The construction of endpoints comes from
[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]].
When $N<L$, a word with inserted zeros can stand for many
integers. The argument counts them with multiplicity.

## High bits of the index

Fix $c\ge0$ and a positive integer $s$. For positive integers
$m,\ell,x_0$ and an integer $0\le K\le cm$, put $n=m+\ell$.
Let the $M\ge1$ free positions of a word form a union of at most
$s$ intervals. Fix all other bits. Give the free letters independent
bias $\alpha\in[1/2,\lambda]$. The word determines a unique index
$v$ modulo $2^n$ such that $x_0+3^K v$ has these first $n$ parities.
Use the least nonnegative representative.

For $d_*\le b\le2/5$ put

$$
 d_{\rm bin}=\frac{\lambda(1-\lambda)}{\lambda^2+(1-\lambda)^2},
 \qquad
 \Phi_*(b)=\frac{(\sqrt{d_{\rm bin}-d_*}-\sqrt{d_{\rm bin}-b})^2}{d_*}.
$$

For $\ell\le bM$, uniformly as $m\to\infty$,

$$
  \max_z\Pr(\lfloor v/2^m\rfloor=z)
                \le 2^{-\ell+M\Phi_*(b)+o(m)}.
$$

The loss is quadratic in the excess of $b$ over $d_*$. In the
count of first contacts this loss must be smaller than the
linear saving from inserting zeros.

## Longer survival

Take $x_0,K,m$ as above and $n=\lfloor m/(1-b)\rfloor$. Let $A$
count the integers $0\le u<2^m$ with $D(x_0+3^K u)>n$. Uniformly
in $x_0,K,b$ for fixed $c$,

$$
 \log\max(1,A)\le\left(1-\frac{\eta-\Phi_*(b)}{1-b}\right)m+o(m).
$$

Let $\nu$ be the positive root of

$$
 d_*(1-d_{\rm bin})\nu^2+\big(1-d_*(1+\eta)\big)\nu-\eta=0.
$$

Uniformly for $z\ge0$,

$$
  \#\{z<x\le z+X:D(x)=\infty\}\le X^{1-\nu+o(1)},
  \qquad 0.92491131<1-\nu<0.92491132.
$$

This counts starts that never descend. If $x$ never reaches one,
then $2x$ also misses one but descends immediately.
