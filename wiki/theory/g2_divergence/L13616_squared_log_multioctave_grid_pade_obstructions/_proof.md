---
name: theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_proof
desc: |
  Complete proof of L13616: all-good-octaves vanishing from L13557 (a) and
  singleton-gap subwindow lower bound, exact cyclic-group count for |S_m(N, w)|
  and union bound on E-subsets, d = 1 Pade (3X - 2) kernel flooding with
  codimension <= 2, and persistent multi-octave resonance and rational twins.
tags: []
sources: []
created: 2026-12-07T10:45:00Z
updated: 2026-12-07T10:45:00Z
---

# theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_proof

[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|..]]

***

This page gives the complete proof of
[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616]].

## Proof of clause (a)

**(1) Automatic vanishing of bad octaves.** For any window
$W = [s, s + N) \subseteq [0, t)$ satisfying
$N \ge \max\bigl(2^{1000}, 5(1 + b(T^s(n))), (10^7 B)^{5/4}\bigr)$, we have
$E(W) \le E_t(n) \le B \le N^{4/5} / 10^7$. Thus the second alternative
$E(W) > N^{4/5}/10^7$ of
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a)]]
cannot occur, forcing the first alternative $\rho(W) > (\log_2 N)/100$, so
$W$ is automatically good. Taking $B = O((\log_2 t)^A)$ shows every octave
above scale $O((\log_2 t)^{5 A / 4})$ is good.

**(2) Singleton-gap sequence.** Fix $c_1 \in (0, 1/10)$. For every $j \ge 10$,
$4 \le m_j = \max\bigl(4, \lceil 4 c_1(j + 1) \rceil\bigr) < 2^{j - 4}$, so
the spacing $s_j := \lfloor 2^j / (m_j + 1) \rfloor$ satisfies $s_j \ge 2$.
Hence consecutive zeros lie at distance at least $2$ (even across shell
boundaries, since $2^j + m_j s_j \le 2^{j+1} - s_j \le 2^{j+1} - 2$ and the
first zero of shell $j + 1$ lies at $2^{j+1} + s_{j+1} \ge 2^{j+1} + 2$), so
every gap of $w$ has length $1$.

Let $[a, b)$ be any window with $b \ge 2^{12}$ and $L = b - a \ge b/2$. Put
$J := \lfloor \log_2 b \rfloor \ge 12$, so $2^J \le b < 2^{J + 1}$,
$a \le b/2 < 2^J$, and $\log_2 L < J + 1$.

- **Case 1 ($b \ge \frac{3}{2} \cdot 2^J$).** Then
  $[2^J, \frac{3}{2} \cdot 2^J) \subseteq [a, b)$. Every
  $r \in \{1, \dots, \lfloor m_J / 2 \rfloor\}$ satisfies
  $r s_J \le \lfloor m_J / 2 \rfloor \frac{2^J}{m_J + 1} < 2^{J - 1}$, so all
  $\lfloor m_J / 2 \rfloor$ corresponding zeros lie inside $[a, b)$. Since
  $m_J \ge 4$,
  $\lfloor m_J / 2 \rfloor \ge \frac{3}{8} m_J \ge \frac{3}{2} c_1(J + 1) > \frac{c_1}{2} \log_2 L$.

- **Case 2 ($b < \frac{3}{2} \cdot 2^J$).** Then
  $a \le b/2 < \frac{3}{4} \cdot 2^J$, so
  $[\frac{3}{4} \cdot 2^J, 2^J) \subseteq [a, b) \cap [2^{J - 1}, 2^J)$.
  Because $m_{J - 1} < 2^{J - 5}$, we have
  $s_{J - 1} > \frac{2^{J - 1}}{m_{J - 1} + 1} - 1 > \frac{7}{8} \cdot \frac{2^{J - 1}}{m_{J - 1} + 1}$.
  Any $r$ with $r s_{J - 1} < 2^{J - 2}$ therefore obeys
  $r < \frac{4}{7}(m_{J - 1} + 1)$. Hence at least
  $m_{J - 1} - \lfloor \frac{4}{7}(m_{J - 1} + 1) \rfloor$ zeros of shell
  $J - 1$ lie in $[\frac{3}{4} \cdot 2^J, 2^J) \subseteq [a, b)$. For every
  integer $m \ge 4$, $m - \lfloor \frac{4}{7}(m + 1) \rfloor \ge \frac{1}{4} m$
  (checking $m = 4$: $4 - 2 = 2 \ge 1$; $m = 5$: $5 - 3 = 2 \ge 5/4$; and
  $m \ge 6$: $m - \frac{4(m + 1)}{7} = \frac{3 m - 4}{7} > \frac{1}{4} m$).
  Therefore
  $\rho([a, b)) \ge \frac{1}{4} m_{J - 1} \ge c_1 J > \frac{c_1}{2}(J + 1) > \frac{c_1}{2} \log_2 L$.

Summing $m_j$ over $10 \le j \le \lfloor \log_2 t \rfloor$ gives
$E_t(w) = 2 c_1 (\log_2 t)^2 + O(\log_2 t)$. Truncating to $K$ ones with
$c_1 \in (1/400, 1/10)$ (so $2 c_1 > 1/402$) and appending one terminal gap
of length $G = \lceil \delta K \rceil - E'$ yields the closed cycle word with
$m = E' + 1 = \Theta((\log_2 K)^2)$.

## Proof of clause (b)

**(1) Exact residue count.** Put $N_0 := N / g$. As $o$ ranges over
$\mathbb{Z}/N\mathbb{Z}$, $m o \bmod N$ takes every multiple $r g$
($0 \le r < N_0$) exactly $g$ times. We have $\|r g / N\| = \|r / N_0\| \le w$
if and only if
$r \in \{0, \dots, \lfloor w N_0 \rfloor\} \cup \{N_0 - \lfloor w N_0 \rfloor, \dots, N_0 - 1\}$.
Because $w < 1/2$, we have $\lfloor w N_0 \rfloor < N_0 / 2 < N_0 - \lfloor w N_0 \rfloor$
whenever $w N_0 \ge 1$ (and when $w N_0 < 1$, only $r = 0$ qualifies). Hence
the two sets intersect only at $r = 0$ and contain exactly
$1 + 2\lfloor w N_0 \rfloor$ distinct values of $r$, yielding

$$
|S_m(N, w)| = g\bigl(1 + 2\lfloor w N_0 \rfloor\bigr) \le g(1 + 2 w N_0) = 2 w N + g.
$$

**(2) Union bound over aligning multipliers.** For any integers
$0 \le K \le N$ and $1 \le E \le N$,

$$
\frac{\binom{K}{E}}{\binom{N}{E}}
= \prod_{j=0}^{E - 1} \frac{K - j}{N - j}
\le \left(\frac{K}{N}\right)^E
$$

(if $K < E$, the left-hand side is $0 \le (K/N)^E$; if $K \ge E$, then
$\frac{K - j}{N - j} \le \frac{K}{N}$ for every $0 \le j < E$). Since
$g = \gcd(m, N) \le m \le M_{\max}$, we have
$|S_m(N, w)| / N \le 2 w + M_{\max}/N = \theta$. Summing over
$1 \le m \le M_{\max}$ bounds the fraction of $E$-subsets of $\{0, \dots, N - 1\}$
aligned by at least one multiplier $m \in [1, M_{\max}]$ by
$M_{\max} \theta^E$. Whenever $\theta < 1$ and
$E > (\log_2 M_{\max}) / \log_2(1/\theta)$, this fraction is strictly less
than $1$, guaranteeing the existence of a non-alignable $E$-subset.

## Proof of clause (c)

**(1) Exact $d = 1$ kernel flooding.** Let
$(P, A) \in \mathcal{K}_D(M_0) \cap \mathbb{Z}[X]^2$ have coefficient height
$\|P\|_\infty, \|A\|_\infty \le H$. Because
$P(X) - S(X) A(X) \in X^{M_0} \mathbb{Z}[X]$ and
$Z + S(2/3) \in 2^N \mathbb{Z}_{(2)} \subseteq 2^{M_0} \mathbb{Z}_{(2)}$,
adding $A(2/3)(Z + S(2/3))$ yields
$P(2/3) + Z A(2/3) \in 2^{M_0} \mathbb{Z}_{(2)}$. Thus
$I := 3^D\bigl(P(2/3) + Z A(2/3)\bigr)$ is an integer divisible by $2^{M_0}$.
Since $|P(2/3)|, |A(2/3)| \le H \sum_{j=0}^D (2/3)^j < 3 H$, we obtain

$$
|I| < 3^{D + 1} H (1 + Z) = 3^{D + 1} H (n + 2) < 2^{M_0},
$$

forcing $I = 0$, i.e. $(P, A) \in \mathcal{K}_0(D)$.

For any $(P_1, A_1) \in \mathcal{K}_{D - 1}(M_0)$, setting
$(P, A) := \bigl((3 X - 2) P_1, (3 X - 2) A_1\bigr)$ gives
$\deg P, \deg A \le D$, $P - S A = (3 X - 2)(P_1 - S A_1) \equiv 0 \pmod{X^{M_0}}$,
and $P(2/3) = A(2/3) = 0$ (hence $(P, A) \in \mathcal{K}_0(D)$), with
$\|(3 X - 2) Q\|_\infty \le 3 \|Q\|_\infty + 2 \|Q\|_\infty = 5 \|Q\|_\infty$.
Multiplication by $3 X - 2$ is injective on $\mathbb{Q}[X]^2$, so
$\dim_{\mathbb{Q}}\bigl((3 X - 2)\mathcal{K}_{D - 1}(M_0)\bigr) = \dim_{\mathbb{Q}} \mathcal{K}_{D - 1}(M_0)$.
Finally, the linear map $\mathcal{K}_D(M_0) \to \mathbb{Q}^2$ reading off the
$X^D$-coefficients of $(P, A)$ has kernel $\mathcal{K}_{D - 1}(M_0)$, so
$\dim_{\mathbb{Q}} \mathcal{K}_D(M_0) \le \dim_{\mathbb{Q}} \mathcal{K}_{D - 1}(M_0) + 2$.

**(2) Persistent double resonance and rational twins.** Writing
$o_r^{(j)} = d_j l_r^{(j)} + \eta_r$ ($|\eta_r| \le d_j / Q_j$) and
$2 G_r^{(j)} = \delta o_r^{(j)} - \tau_r$ ($0 \le \tau_r < 2$) for
$r \in \{1, 2\}$ gives

$$
\frac{2 G_r^{(j)}}{\delta d_j}
= l_r^{(j)} + \frac{\eta_r}{d_j} - \frac{\tau_r}{\delta d_j},
$$

whence $\|2 G_1^{(j)} / (\delta d_j)\| \le 1/Q_j + 2/(\delta d_j)$ and
$\|2(G_1^{(j)} + G_2^{(j)}) / (\delta d_j)\| \le 2/Q_j + 4/(\delta d_j)$
simultaneously across all octaves $j$. For the periodic rational twin
$Z_{\mathrm{rat}, j} = 2^{K_j}(2^{G_j} - 1)/(2^{p_j} - 3^{K_j})$ with
$p_j = K_j + G_j$, geometric summation yields the exact telescoping identity

$$
Z_{\mathrm{rat}, j} +
\sum_{g=1}^k 3^{-g K_j}\bigl(2^{g p_j} - 2^{g p_j - G_j}\bigr)
= Z_{\mathrm{rat}, j} \left(\frac{2^{p_j}}{3^{K_j}}\right)^k
\in 2^{k p_j + K_j} \mathbb{Z}_{(2)},
$$

since $2^{p_j} - 3^{K_j}$ is odd and $2^{K_j}$ divides the numerator of
$Z_{\mathrm{rat}, j}$. $\blacksquare$
