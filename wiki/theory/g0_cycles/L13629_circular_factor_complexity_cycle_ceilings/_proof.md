---
name: theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_proof
desc: |
  Proof of L13629: pigeonhole repeated circular factor of length m < n,
  Terras 2-adic divisibility 2^m <= |x_j - x_u| < x_(k*), odd-integer
  harmonic product bound, and effective K ceilings via L328 and L13628
  Part 1 giving four unconditional cycle exclusions.
tags: []
sources: []
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:45:41Z
---

# theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_proof

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|..]]

***

This page proves
[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629]].
Part 1 is completely self-contained. Part 2 consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1),
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
(tier 1, Lemma 4.1(i)), and Part 1 `(1a)` of
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
(unconditional).

## 1. Proof of Part 1 (universal circular complexity floor)

Let $C = \{x_0, x_1, \dots, x_{n-1}\}$ be a nontrivial positive
$T$-cycle of least period $n$ ($x_{i+1} = T(x_i)$, indices modulo $n$),
indexed with $x_0 = x_{\min}$. Let $w_i := x_i \bmod 2 \in \{0, 1\}$,
$O(k) := \sum_{t=0}^{k-1} w_t$, and
$p_w^\circ(m) := \#\{w[i : i + m \bmod n] : 0 \le i < n\}$.

Suppose $1 \le m < n$ and $p := p_w^\circ(m) < n$. Among the $p + 1 \le n$
circular factors $w[0 : m], w[1 : m + 1], \dots, w[p : p + m]$, the
pigeonhole principle yields indices $0 \le u < j \le p$ with
$w[u : u + m] = w[j : j + m]$. Because $0 < j - u \le p < n$ and $n$ is
the least period of $C$, $x_u \ne x_j$. By induction on $t = 0, \dots, m$,
$T^t(x)$ has the exact affine form $2^t T^t(x) = 3^{o_t} x + c_t$
determined by the length-$t$ parity word of $x$; subtracting at $x_u$
and $x_j$ gives $2^m(T^m(x_j) - T^m(x_u)) = 3^{o_m}(x_j - x_u)$, whence
$2^m \mid (x_j - x_u)$ since $\gcd(2^m, 3^{o_m}) = 1$. As $x_u$ and
$x_j$ are distinct positive integers,

$$
2^m \le |x_j - x_u| < \max(x_u, x_j) =: x_{k^*}
$$

with $k^* \in \{u, j\} \subseteq [0, p]$.

- **Clause (1a).** Since $x_{k^*} \le x_{\max}$, $p_w^\circ(m) < n$
  implies $2^m < x_{\max}$, i.e., $m < \log_2 x_{\max}$. Contrapositively,
  every integer $m \ge \lceil \log_2 x_{\max} \rceil$ satisfies
  $p_w^\circ(m) = n$ (for $m \ge n$ the same holds because the $n$
  rotations of a primitive length-$n$ word are pairwise distinct).
- **Clause (1b).** Because $x_0, \dots, x_{n-1}$ are pairwise distinct
  positive integers and $k^* \le p < n$, the $s := O(k^*)$ odd values
  $x_r$ ($0 \le r < k^*$, $w_r = 1$) are pairwise distinct positive odd
  integers. Sorting them as $x_{r_{(1)}} < \dots < x_{r_{(s)}}$ gives
  $x_{r_{(i)}} \ge 2i - 1$ for $1 \le i \le s$. For $s \ge 1$, the
  integral comparison $\sum_{i=2}^s \frac{1}{2i - 1} \le \int_1^s \frac{dt}{2t - 1} = \frac{1}{2}\ln(2s - 1)$
  yields

$$
\sum_{\substack{0 \le r < k^* \\ w_r = 1}} \frac{1}{3 x_r} \le \frac{1}{3}\sum_{i=1}^{s} \frac{1}{2i - 1} \le \frac{1}{3} + \frac{1}{6}\ln(2s - 1) \le \frac{1}{3} + \frac{1}{6}\ln(2 k^* + 1),
$$

  which also holds trivially when $s = 0$ (left-hand side $0$). Applying
  $1 + t \le e^t$ to the exact orbit product gives

$$
x_{k^*} = x_{\min}\cdot\frac{3^{O(k^*)}}{2^{k^*}} \prod_{\substack{0 \le r < k^* \\ w_r = 1}}\left(1 + \frac{1}{3 x_r}\right) \le x_{\min}\cdot e^{1/3}(2 k^* + 1)^{1/6}\cdot \frac{3^{O(k^*)}}{2^{k^*}}.
$$

  Taking $\log_2$ of $2^m < x_{k^*}$ and using $k^* \le p$ gives

$$
m < \bigl(O(k^*)\log_2 3 - k^*\bigr) + \log_2 x_{\min} + \frac{1}{6}\log_2(2p + 1) + \frac{1}{3\ln 2} \le \max_{0 \le k \le p} \bigl(O(k)\log_2 3 - k\bigr) + \log_2 x_{\min} + \frac{1}{6}\log_2(2p + 1) + \frac{1}{3\ln 2}.
$$

## 2. Proof of Part 2 (effective cycle ceilings and exclusions)

By `L13496` Lemma 4.1(i),
$0 < n - K\theta = \sum_{x \in C_{\mathrm{odd}}} \log_2(1 + \frac{1}{3x}) < \frac{K}{3 x_{\min}\ln 2}$.
By `L328` at $p = n$, $q = K \ge 1$,
$n - K\theta > \frac{1}{360 K^{133/10}}$, yielding
$x_{\min} < \frac{120}{\ln 2} K^{143/10}$ (for all $K \ge 1$). By
`L13628` Part 1 `(1a)` (unconditional), $n = \lceil K\theta \rceil$, so
$\theta K < n < \theta K + 1$.

Assume $p_w^\circ(m) \le \kappa m + C_0$ for all $1 \le m < n$
($\kappa \ge 1$, $C_0 \ge 0$) and
$O(k)\log_2 3 - k \le \delta k + \Delta$ for all $0 \le k < n$
($\delta \ge 0$), with $\delta\kappa < 1$. If $n > \kappa + C_0 + 1$,
put $m := \lfloor (n - 1 - C_0)/\kappa \rfloor$. Since
$(n - 1 - C_0)/\kappa > 1$, $\kappa \ge 1$, and $C_0 \ge 0$, we have
$1 \le m \le n - 1 < n$, $p := p_w^\circ(m) \le \kappa m + C_0 \le n - 1 < n$,
and $m > (\theta K - 1 - C_0)/\kappa - 1$. Moreover
$2p + 1 \le 2n - 1 < 2(K\theta + 1) - 1 = 2\theta K + 1 < 4K + 1$
(since $\theta < 2$). Using $\delta \ge 0$, every $0 \le k \le p$
satisfies
$O(k)\log_2 3 - k \le \delta k + \Delta \le \delta p + \Delta \le \delta(\kappa m + C_0) + \Delta$.
Substituting into Part 1 and moving $\delta\kappa m$ to the left-hand
side yields

$$
(1 - \delta\kappa)\!\left(\frac{\theta K - 1 - C_0}{\kappa} - 1\right) < (1 - \delta\kappa) m < \Delta + \delta C_0 + \log_2\!\left(\frac{120}{\ln 2}\right) + \frac{143}{10}\log_2 K + \frac{1}{6}\log_2(4K + 1) + \frac{1}{3\ln 2}.
$$

Because $1 - \delta\kappa > 0$, the left-hand side grows linearly in $K$
while the right-hand side grows logarithmically, so the inequality
forces an explicit finite upper bound on $K$. Exact 256-bit ball
evaluation (`evidence/main.py`) certifies, for all four parameter
tuples, that the left-hand side strictly exceeds the right-hand side at
$K_{\max} + 1$ with strictly positive derivative in $K$ for all
$K \ge K_{\max} + 1$, and that $\theta \cdot 12276 > \kappa + C_0 + 1$
(ruling out the $n \le \kappa + C_0 + 1$ branch for $K \ge 12276$):

- $(\kappa, C_0, \delta, \Delta) = (1, 1, b, 0)$: $K \le 180 < 12276$;
- $(\kappa, C_0, \delta, \Delta) = (8/5, 1, b, 0)$: $K \le 2745 < 12276$;
- $(\kappa, C_0, \delta, \Delta) = (10, 10, 0, 10)$: $K \le 1043 < 12276$;
- $(\kappa, C_0, \delta, \Delta) = (50, 10, 0, 100)$: $K \le 9482 < 12276$.

Each ceiling contradicts `L13628` Part 1's unconditional floor
$K \ge 12276$, excluding every nontrivial positive $T$-cycle in all four
classes. $\square$
