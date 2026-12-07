---
name: theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_proof
desc: |
  Self-contained proof of L13592: golden-ratio optimization of
  (x^2 + 2x)/(x^2 + 1), exact q-binomial Pade vanishing and 2-adic
  valuation V_k, exact denominator clearing Lambda_k = 3^(b D_k + f m),
  oddness of Q_hat_k, archimedean norm bounds via c_q = (q; q)_infty,
  linear-in-precision rational height floor, and irrationality.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_proof

[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|..]]

***

This page proves
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]].
The argument is completely self-contained and consumes no corpus claim
or external theorem.

## Setting

Put $\phi = \frac{1 + \sqrt{5}}{2} = 1.6180339...$. Let
$\alpha, b \ge 1$ and $e, f \ge 0$ be integers such that $2^\alpha < 3^b$
and

$$
\phi \, \alpha > b \log_2 3 \qquad \left(\text{equivalently } \frac{\alpha}{b} > \frac{\log_2 3}{\phi} = 0.979560696...\right).
$$

Set $q = 2^\alpha / 3^b \in (0, 1)$, $u = 2^e / 3^f > 0$,
$U_1 = \max(1, u)$, $c_q = \prod_{i=1}^\infty (1 - q^i)$, and

$$
T_q(u) = \sum_{\ell=0}^{\infty} q^{\binom{\ell}{2}} u^\ell \in \mathbb{Z}_2.
$$

For integers $p \ge s \ge 1$, set

$$
\Delta(p, s; \alpha, b) = \frac{(p^2 + 2ps)\alpha - (p^2 + s^2) b \log_2 3}{2}.
$$

## 1. Existence of $(p, s)$ and positivity of $c_q$

For real $x \ge 1$, the rational function
$g(x) = (x^2 + 2x)/(x^2 + 1)$ satisfies

$$
g(\phi) = \frac{\phi^2 + 2\phi}{\phi^2 + 1} = \frac{3\phi + 1}{\phi + 2} = \phi
$$

because $\phi^2 = \phi + 1$. By continuity of $g$ and density of
$\mathbb{Q} \cap [1, \infty)$, the inequality $\phi \alpha > b \log_2 3$
implies the existence of integers $p \ge s \ge 1$ with
$g(p/s) > (b \log_2 3)/\alpha$, which is equivalent to
$\Delta(p, s; \alpha, b) > 0$. Whenever $\alpha \ge b$, the choice
$(p, s) = (2, 1)$ gives $g(2) = 8/5 = 1.6 > 1.5849625... = \log_2 3 \ge (b \log_2 3)/\alpha$.

Since $0 < q < 1$, choose an integer $i_0 \ge 1$ with
$q^{i_0} \le (1 - q)/2$. Then $\sum_{i \ge i_0} q^i = q^{i_0}/(1 - q) \le 1/2$.
By induction on $N \ge i_0$,
$\prod_{i=i_0}^{N}(1 - q^i) \ge 1 - \sum_{i=i_0}^{N} q^i \ge 1/2$, so
$c_q = (q; q)_\infty \ge \frac{1}{2}\prod_{i=1}^{i_0 - 1}(1 - q^i) > 0$.

## 2. Exact Padé order and $2$-adic valuation

Fix $p \ge s \ge 1$ with $\Delta(p, s; \alpha, b) > 0$ and an integer
$k \ge 1$. Put $m = p k$, $n = s k$,
$D_k = \frac{m(m-1)}{2} + \frac{n(n+1)}{2} = \frac{(p^2+s^2)k^2 + (s-p)k}{2}$,
and $\Lambda_k = 3^{b D_k + f m}$. Define

$$
Q_{m,n}(Y) = \sum_{j=0}^{n} (-1)^j \begin{bmatrix} n \\ j \end{bmatrix}_q q^{j m} Y^j, \qquad P_{m,n}(Y) = \sum_{\ell=0}^{m} \left(\sum_{j=0}^{\min(\ell, n)} (-1)^j \begin{bmatrix} n \\ j \end{bmatrix}_q q^{j m + \binom{\ell-j}{2}}\right) Y^\ell.
$$

The Gaussian binomial
$\begin{bmatrix} n \\ j \end{bmatrix}_q = \prod_{i=1}^j (1 - q^{n-j+i})/(1 - q^i)$
lies in $\mathbb{Z}[q]$ of degree $j(n - j)$ with constant term $1$ (by
induction from Pascal's $q$-identity
$\begin{bmatrix} n \\ j \end{bmatrix}_q = \begin{bmatrix} n - 1 \\ j \end{bmatrix}_q + q^{n - j}\begin{bmatrix} n - 1 \\ j - 1 \end{bmatrix}_q$),
and satisfies the $q$-binomial theorem

$$
\sum_{j=0}^n (-1)^j \begin{bmatrix} n \\ j \end{bmatrix}_q q^{\binom{j}{2}} v^j = (v; q)_n = \prod_{i=0}^{n-1}(1 - q^i v)
$$

(likewise immediate by induction on $n$: multiplying $(v; q)_{n-1}$ by
$(1 - q^{n-1} v)$ shifts the $j$-th coefficient via Pascal's $q$-identity).

For every $\ell \ge m + 1$ (hence $\ell > n$ since $m \ge n$), the
coefficient $r_\ell$ of $Y^\ell$ in $Q_{m,n}(Y) T_q(Y)$ satisfies, via
$\binom{\ell - j}{2} = \binom{\ell}{2} - (\ell - 1)j + \binom{j}{2}$,

$$
r_\ell = \sum_{j=0}^{n} (-1)^j \begin{bmatrix} n \\ j \end{bmatrix}_q q^{j m + \binom{\ell - j}{2}} = q^{\binom{\ell}{2}} \sum_{j=0}^{n} (-1)^j \begin{bmatrix} n \\ j \end{bmatrix}_q q^{\binom{j}{2}} (q^{m + 1 - \ell})^j = q^{\binom{\ell}{2}} (q^{m + 1 - \ell}; q)_n.
$$

- For $m + 1 \le \ell \le m + n$: the factor with index
  $i = \ell - m - 1 \in \{0, \dots, n - 1\}$ is $1 - q^0 = 0$, so
  $r_\ell = 0$.
- For $\ell \ge m + n + 1$: every exponent $m + 1 - \ell + i$
  ($0 \le i \le n - 1$) is strictly negative. Writing
  $1 - q^{-t} = -q^{-t}(1 - q^t)$, where $1 - q^t$ is a $2$-adic unit
  (since $v_2(q) = \alpha \ge 1$), the sum of the negated exponents is
  $\sum_{i=0}^{n-1}(\ell - m - 1 - i) = n(\ell - m - 1) - \binom{n}{2}$,
  so

$$
v_2(r_\ell u^\ell) = \alpha\left(\binom{\ell}{2} - n(\ell - m - 1) + \binom{n}{2}\right) + e \ell.
$$

From $\ell$ to $\ell + 1$, this valuation increases by
$\alpha(\ell - n) + e \ge \alpha(m + 1) + e > 0$. Therefore the leading
term $\ell = m + n + 1$ is the unique term of strictly smallest $2$-adic
valuation in $R_k = Q_{m,n}(u) T_q(u) - P_{m,n}(u) = \sum_{\ell \ge m+n+1} r_\ell u^\ell$,
proving $R_k \ne 0$ and

$$
v_2(R_k) = \alpha\left(\binom{m+n+1}{2} - n^2 + \binom{n}{2}\right) + e(m + n + 1) = \alpha\left(\frac{m(m+1)}{2} + m n\right) + e(m + n + 1) = V_k.
$$

## 3. Integrality, oddness, and archimedean bounds

- In $Q_{m,n}(u)$, term $j \in [0, n]$ has $q$-degree
  $j(n - j) + j m = j(m + n - j) \le m n$ (as $m \ge n \ge j$) and
  $u$-degree $j \le n \le m$. Because $D_k - m n = \binom{m - n}{2} \ge 0$,
  $\Lambda_k = 3^{b D_k + f m}$ clears every denominator of $Q_{m,n}(u)$.
- In $P_{m,n}(u)$, each summand with $0 \le j \le n$ and
  $0 \le \ell - j \le m - j$ has $q$-degree at most

$$
h(j) = j(n - j) + j m + \binom{m - j}{2} = \frac{m(m-1)}{2} + j\left(n + \frac{1}{2}\right) - \frac{j^2}{2}.
$$

  Since $h(j + 1) - h(j) = n - j \ge 0$ for $0 \le j < n$,
  $h(j) \le h(n) = \frac{m(m-1)}{2} + \frac{n(n+1)}{2} = D_k$, and the
  $u$-degree is $\ell \le m$. Hence
  $\widehat{Q}_k = \Lambda_k Q_{m,n}(u)$ and
  $\widehat{P}_k = \Lambda_k P_{m,n}(u)$ lie in $\mathbb{Z}$.

- Because $\begin{bmatrix} n \\ j \end{bmatrix}_q \in \mathbb{Z}[q]$
  and $v_2(q) = \alpha \ge 1$, every $j \ge 1$ term of $Q_{m,n}(u)$ has
  $v_2 \ge \alpha m + e \ge 1$, while the $j = 0$ term is $1$. Since
  $\Lambda_k$ is odd, $\widehat{Q}_k$ is odd ($v_2(\widehat{Q}_k) = 0$).
- Because $0 < q < 1$,
  $0 < \begin{bmatrix} n \\ j \end{bmatrix}_q \le \prod_{i=1}^j (1 - q^i)^{-1} < c_q^{-1}$
  for all $0 \le j \le n$, yielding
  $|Q_{m,n}(u)| \le c_q^{-1}(n + 1) U_1^n$ and
  $|P_{m,n}(u)| \le c_q^{-1} \sum_{\ell=0}^m (\ell + 1) U_1^\ell \le c_q^{-1}(m + 1)^2 U_1^m$
  (using $\sum_{\ell=0}^m (\ell + 1) = (m+1)(m+2)/2 \le (m+1)^2$).

This establishes clause (a).

## 4. Height floor and irrationality

Let $A/B \in \mathbb{Q}$ ($B \ge 1$ odd, $\gcd(A, B) = 1$,
$H = \max(|A|, B)$) satisfy $v_2(A/B - T_q(u)) > V_k$. Then

$$
M_k = A \widehat{Q}_k - B \widehat{P}_k = B \Lambda_k \bigl(Q_{m,n}(u)(A/B - T_q(u)) + R_k\bigr) \in \mathbb{Z}.
$$

Because $B$, $\Lambda_k$, and $Q_{m,n}(u)$ are $2$-adic units and
$v_2(A/B - T_q(u)) > V_k = v_2(R_k)$, the ultrametric triangle
inequality yields $v_2(M_k) = V_k < \infty$, so $M_k \ne 0$. Hence

$$
2^{V_k} \le |M_k| \le H(|\widehat{Q}_k| + |\widehat{P}_k|) \le 2 c_q^{-1} (m + 1)^2 U_1^m \Lambda_k H.
$$

Taking $\log_2$ gives the first inequality of clause (b), since

$$
V_k - \log_2 \Lambda_k = \frac{(p^2 + 2 p s)\alpha - (p^2 + s^2) b \log_2 3}{2} k^2 + O_{p,s,\alpha,b,e,f}(k) = \Delta(p, s; \alpha, b) k^2 + O_{p,s,\alpha,b,e,f}(k).
$$

For the linear-in-$W$ bound ($W \ge 1$): if $W \le V_1$, then
$\log_2 H \ge 0$ holds once the $O(\sqrt{W})$ constant absorbs $V_1$;
if $W > V_1$, picking the maximal integer $k \ge 1$ with $V_k < W$ gives
$V_{k+1} \ge W$, so $k = \sqrt{2 W / (\alpha(p^2 + 2ps))} - O(1)$ and
$V_k = W - O(\sqrt{W})$, whence

$$
\log_2 H(A/B) \ge \left(1 - \frac{p^2 + s^2}{p^2 + 2 p s} \frac{b \log_2 3}{\alpha}\right) W - O_{p,s,\alpha,b,e,f}(\sqrt{W}),
$$

proving clause (b).

Finally, for clause (c): if $T_q(u) = A/B \in \mathbb{Q}$ in lowest
terms, then $B$ is odd (as $T_q(u) \in \mathbb{Z}_2$ has $v_2 \ge 0$)
and $v_2(A/B - T_q(u)) = \infty > V_k$ for every $k \ge 1$. Letting
$k \to \infty$ in clause (b) sends the right side to $+\infty$ (since
$\Delta(p, s; \alpha, b) > 0$), contradicting $\log_2 H < \infty$.
$\blacksquare$
