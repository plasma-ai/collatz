# Frozen statement extraction for L13586

```yaml
statement: |
  T is the shortcut map on positive integers (T(x) = x/2 for even x,
  (3x + 1)/2 for odd x); for odd z >= 1 put e(z) = v2(3z + 1) and
  O(z) = (3z + 1)/2^(e(z)). Put d(x) = v2(x + 1) and
  G(x) = max_(j >= 0) (3 d(T^j(x)) - 2j) (an attained maximum); x is
  present-dominated (pd) when G(x) = 3 d(x). An orbit of T satisfies H1
  when for every integer V >= 0 only finitely many pd times t have
  d(T^t(n)) <= V. For real W > 1, a band system of width W below X is a
  nonempty finite list of reals 1 <= L_1 < ... < L_J with L_(j+1) >= 2 W L_j
  and W L_J <= X; its bands are [L_j, W L_j) and U is their union. Let
  m = ceil(log_(3/2) W) >= 1 be the least integer with (3/2)^m >= W.
  (a) For every real W > 1, every orbit of O, every band system of width W
  below X, and every stretch of N >= 0 consecutive odd values z_1, ..., z_N:
  let D_in be the number of values outside U strictly between the first and
  last values of the stretch in U (0 if none lies in U), D_out the number
  outside U before the first or after the last value in U (N if none lies in
  U), D_0 = D_in + D_out, and K_m the number of values in the stretch that
  are pd with depth d(z) <= m. Then
  2N <= 5(m + 1) D_in + 2 D_out + 3 log2(X + 1) + 5 K_m + 5m - 6
     <= 5(m + 1) D_0 + 3 log2(X + 1) + 5 K_m + 5m - 6.
  (b) Fix W > 1 and eps in (0, 2). On any orbit of T satisfying H1, letting
  K_0(m) be the finite number of odd pd times with depth at most m, every
  X > 1, every band system of width W below X, and every stretch of N
  consecutive odd values with D_0 <= ((2 - eps) / (5(m + 1))) N satisfies
  N <= (3 / eps) log2(X + 1) + (5 K_0(m) + 5m - 6) / eps.
  [map: shortcut T and odd-point Syracuse map O]
```

## Statement

Let $T(x)=x/2$ for even $x\ge1$ and $T(x)=(3x+1)/2$ for odd $x\ge1$.
For odd $z\ge1$, put $e(z)=v_2(3z+1)$ and $O(z)=(3z+1)/2^{e(z)}$. Put
$d(x)=v_2(x+1)$ and $G(x)=\max_{j\ge0}(3d(T^j(x))-2j)$, which is an
attained maximum. A value $x$ is **present-dominated (pd)** when
$G(x)=3d(x)$. An orbit of $T$ satisfies **`H1`** when for every integer
$V\ge0$, only finitely many pd times $t$ have $d(T^t(n))\le V$.

For any real $W>1$, a **band system of width $W$ below $X$** is a
nonempty finite sequence of reals $1\le L_1<\cdots<L_J$ ($J\ge1$) with
$L_{j+1}\ge 2WL_j$ for $1\le j<J$ and $WL_J\le X$. Its bands are the
pairwise disjoint intervals $[L_j,WL_j)$, and
$U=\bigcup_{j=1}^J[L_j,WL_j)$. Let $m=\lceil\log_{3/2}W\rceil\ge1$ be
the least integer with $(3/2)^m\ge W$.

**Claim.**

- **(a) Arbitrary-width band inequality.** For every real $W>1$, every
  orbit of $O$, every band system of width $W$ below $X$, and every
  stretch of $N\ge0$ consecutive odd values $z_1,\dots,z_N$: let
  $D_{\mathrm{in}}$ be the number of values outside $U$ strictly
  between the first and last values of the stretch in $U$ ($0$ if none
  lies in $U$), $D_{\mathrm{out}}$ the number outside $U$ before the
  first or after the last value in $U$ ($N$ if none lies in $U$),
  $D_0=D_{\mathrm{in}}+D_{\mathrm{out}}$, and $K_m$ the number of
  values in the stretch that are pd with depth $d(z)\le m$. Then

  $$
  2N\le 5(m+1)D_{\mathrm{in}}+2D_{\mathrm{out}}+3\log_2(X+1)+5K_m+5m-6
  \le 5(m+1)D_0+3\log_2(X+1)+5K_m+5m-6.
  $$

- **(b) Logarithmic residence under `H1`.** Fix $W>1$ and
  $\varepsilon\in(0,2)$, and let $m=\lceil\log_{3/2}W\rceil$. On any
  orbit of $T$ satisfying `H1`, let $K_0(m)$ be the finite number of
  odd pd times of the orbit with depth at most $m$. Then for every
  $X>1$, every band system of width $W$ below $X$, and every stretch of
  $N$ consecutive odd values with
  $D_0\le\frac{2-\varepsilon}{5(m+1)}N$,

  $$
  N\le\frac{3}{\varepsilon}\log_2(X+1)+\frac{5K_0(m)+5m-6}{\varepsilon}.
  $$
