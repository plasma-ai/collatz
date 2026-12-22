---
name: theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival
desc: |
  A parity bias determines the leading entropy
  of the high input bits. Among inputs surviving
  one bit length, a further positive fraction of
  that length costs an exponential factor.
tags: []
sources: []
id: L13842
statement: |
  Write W_N for the first N shortcut parities,
  theta=log_2 3, beta=1-theta/2. For X in [0,2^N)
  at relative entropy o(N) in W_N from product
  bias p in (0,1), put h=H_2(p), v=1-h,
  u=max(v,1-p theta). For all 0<=L<=N the
  conditional entropy in bits of X given floor(X/2^L)
  is L-v min(N,L/u)+o(N). For p=1/theta,
  the number of positive integers x<2^N with
  T^i x>=x for 1<=i<=N is 2^(hN+O(log N)).
  Extending the test through (1+delta)N for fixed
  delta>0 bounds the count by 2^((h-eta)N)
  for some eta>0. The simultaneous estimates (2)
  hold with exponentially small exceptional fraction.
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13840, L13841]
created: 2026-12-13T13:36:23Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_proof|_proof]]: Read a high interval of the endpoint
to locate the high input digits. Use a
shorter prefix when mergers lose information.
Apply the future law to large subfamilies
of survivors.

***

**The first $N$ parities of survivors have a critical
bias. Immediately beyond those $N$ steps, their odd
counts follow the fair rate on the linear scale.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and write $W_n(x)$ for
the first $n$ parities starting at $x$, $J_n(x)$ for their
sum. Use binary logs and entropies. Fix $0<p<1$ and set
$$
 \theta=\log 3,\quad \beta=1-\theta/2,\quad a=p\theta,
 \quad h=H_2(p),\quad v=1-h,\quad u=\max(v,1-a)>0 .
$$
Take $X$ in $\{0,\ldots,2^N-1\}$ such that $W_N(X)$
has relative entropy $o(N)$ from independent bits of bias
$p$. Uniformly over integers $0\le L\le N$,
$$
 H(X\mid\lfloor X/2^L\rfloor)=L-v\min(N,L/u)+o(N).             \tag{1}
$$

Now take $p=1/\theta$. Write $S_N$ for the positive integers
$x<2^N$ with $T^i x\ge x$ for $1\le i\le N$. Then
$|S_N|=2^{hN+O(\log N)}$. For every fixed $\epsilon>0$
there is $\eta>0$ such that for all sufficiently large $N$,
except on a fraction at most $2^{-\eta N}$ of $S_N$,
simultaneously for $0\le j\le N/\beta$,
$$
 \begin{aligned}
 |J_j(T^N x)-j/2|&<\epsilon N,\\
 |\log(1+T^{N+j}x)-(N-\beta j)|&<\epsilon N .
 \end{aligned}                                                \tag{2}
$$
For any fixed $\delta>0$ at most $2^{(h-\eta')N}$ members
survive through $\lfloor(1+\delta)N\rfloor$ for some
$\eta'>0$ and all sufficiently large $N$.

Assume the finite-place rational Subspace Theorem.

## Roadmap

At $p=3/4$ formula (1) is $(L-vN)_++o(N)$. At $p=1/2$
it is $L+o(N)$. The error does not give an estimate at a
single prescribed value of the high digits. The survival
estimate leaves room for individual inputs that never drop.
