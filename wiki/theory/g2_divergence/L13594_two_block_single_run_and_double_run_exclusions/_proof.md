---
name: theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_proof
desc: |
  Self-contained proof of L13594: inline derivation of the unified
  fixed-point 2-adic series, 2-adic Liouville truncation bound for the
  single-run and exponential-gap criteria, explicit positive-entropy
  sublanguage F_eps, and generalized Theorem DR-0 via growth envelope,
  pigeonhole on M_i, prefix-free periodicity exclusion, and
  ord_(2^E)(3) = 2^(E-2).
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_proof

[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|..]]

***

This page proves
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]].
The argument is completely self-contained and consumes no corpus claim
or external theorem.

## 1. Setup and fixed-point $2$-adic series

Let $B_0, B_1 \in \{0, 1\}^+$ be nonempty shortcut-$T$ parity words of
lengths $L_a \ge 1$ and odd counts $O_a \ge 1$ ($a \in \{0, 1\}$), with
affine block maps $B_a(x) = (3^{O_a} x + C_a) / 2^{L_a}$,
$D_a = 3^{O_a} - 2^{L_a} > 0$, $r_a = 2^{L_a} / 3^{O_a} \in (0, 1)$,
distinct fixed points $x^*_a = -C_a / D_a \in \mathbb{Q}$
($x^*_0 \ne x^*_1$), and log-growth rates
$g(a) = O_a \log_2 3 - L_a > 0$. Put
$K_\Delta = D_1 C_0 - D_0 C_1 = D_0 D_1 (x^*_1 - x^*_0) \ne 0$ and
$v_* = v_2(K_\Delta) \ge 0$. For $c = (a_0, a_1, \dots) \in \{0, 1\}^{\mathbb{N}}$,
set $G_m = \sum_{i=0}^{m-1} g(a_i)$.

If $c$ has infinitely many ones at $0 \le I_0 < I_1 < \dots$, let
$x_i \in \mathbb{Z}_2$ be the state before block $i$ ($x_0 = x(c)$,
$x_{i+1} = B_{a_i}(x_i)$) and put $z_i = x_i - x^*_0 \in \mathbb{Z}_2$
(as $D_0$ is odd). Since $B_a(x) - x^*_a = r_a^{-1}(x - x^*_a)$,
$z_i = r_{a_i} z_{i+1} - a_i(1 - r_1)(x^*_0 - x^*_1)$. Inducting on $N$
with $\Pi_i = \prod_{m=0}^{i-1} r_{a_m}$ ($\Pi_0 = 1$) gives
$z_0 = \Pi_N z_N - (1 - r_1)(x^*_0 - x^*_1)\sum_{0 \le i < N,\, a_i = 1} \Pi_i$.
Since $v_2(\Pi_N) \ge N \min(L_0, L_1) \to \infty$ and
$\Pi_{I_k} = r_0^{I_k - k} r_1^k$, letting $N \to \infty$ in
$\mathbb{Q}_2$ yields

$$
x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) \sum_{k=0}^{\infty} r_0^{I_k - k} r_1^k. \tag{1.1}
$$

## 2. Proof of clause (a)

Put $g_K = I_{K+1} - I_K - 1 \ge 0$. By (1.1), since
$(1 - r_1)(x^*_0 - x^*_1) \in \mathbb{Q}^\times$, it suffices to show
$S_\infty = \sum_{k=0}^\infty r_0^{I_k - k} r_1^k \notin \mathbb{Q}$.

**Clause (a1) (single-run criterion).** Put
$P_k = O_0(I_k - k) + O_1 k$ and $Q_k = L_0(I_k - k) + L_1 k$. Because
$I_{k+1} - I_k = g_k + 1 \ge 1$, both
$P_{k+1} - P_k = O_0 g_k + O_1 \ge 1$ and
$Q_{k+1} - Q_k = L_0 g_k + L_1 \ge 1$ are strictly positive. Let
$S_K = \sum_{k=0}^K r_0^{I_k - k} r_1^k$. Then
$3^{P_K} S_K \in \mathbb{Z}$, and in $\mathbb{R}$ we have
$0 < S_K < \sum_{k=0}^\infty \rho^{I_k} \le 1/(1 - \rho)$, where
$\rho = \max(r_0, r_1) < 1$ (since the $I_k$ are distinct nonnegative
integers). In $\mathbb{Q}_2$, the $k = K + 1$ term has strictly smallest
$2$-adic valuation, so $v_2(S_\infty - S_K) = Q_{K+1} < \infty$ and
$S_\infty \ne S_K$.

Suppose $S_\infty = A'/B' \in \mathbb{Q}$ in lowest terms; since
$S_\infty \in \mathbb{Z}_2$, $B' \ge 1$ is odd. Then
$M_K = B' \cdot 3^{P_K}(S_\infty - S_K) \in \mathbb{Z} \setminus \{0\}$
satisfies $v_2(M_K) = Q_{K+1}$ and
$|M_K| \le (|A'| + B'/(1 - \rho)) 3^{P_K}$. Taking $\log_2$ gives

$$
Q_{K+1} - P_K \log_2 3 \le \log_2\!\left(|A'| + \frac{B'}{1 - \rho}\right) \qquad \text{for all } K \ge 0.
$$

Among $\{0, \dots, I_K - 1\}$ there are $K$ ones and $I_K - K$ zeros,
so $P_K \log_2 3 - Q_K = G_{I_K}$, and hence

$$
Q_{K+1} - P_K \log_2 3 = Q_K + L_1 + L_0 g_K - P_K \log_2 3 = L_0 g_K + L_1 - G_{I_K}.
$$

This contradicts $\limsup_{K \to \infty}(L_0 g_K - G_{I_K}) = +\infty$,
proving $x(c) \notin \mathbb{Q}$.

**Clause (a2) (exponential-gap corollary).** If $K = o(I_K)$, then
$G_{I_K} = (O_0 \log_2 3 - L_0) I_K + O(K)$ and
$L_0 g_K = L_0(I_{K+1} - I_K) - L_0$, so

$$
L_0 g_K - G_{I_K} = I_K \left(L_0 \frac{I_{K+1}}{I_K} - O_0 \log_2 3 + o(1)\right).
$$

Whenever $\limsup_{K \to \infty} I_{K+1}/I_K > (O_0 \log_2 3)/L_0$, this
tends to $+\infty$ along a subsequence and clause (a1) applies. The
exact thresholds $(O_a \log_2 3)/L_a$ are: $1.0255639...$ for `L1206`
$B_0$, $1.0302256...$ for `L1206` $B_1$, $1.0566416...$ for `L9960`,
and $1.1321160...$ for `L9400`.

**Clause (a3) (explicit positive-entropy excluded sublanguage).** Put
$g_{\max} = \max(g(0), g(1))$ and $\beta = (g_{\max} + \varepsilon)/L_0$.
Define inductively $N_0 = 2$, $t_r = \lceil \beta N_r \rceil + r$, and
$N_{r+1} = (r + 2)(N_r + t_r + 1)$ for $r \ge 0$. Let
$\mathcal{F}_\varepsilon \subset \{0, 1\}^{\mathbb{N}}$ consist of all
sequences $c$ with $a_{N_r - 1} = 1$, $a_i = 0$ for
$N_r \le i < N_r + t_r$, and $a_{N_r + t_r} = 1$ for every $r \ge 0$,
and arbitrary bits in $\{0, 1\}$ at all other indices.

Because $N_{r+1} - 1 \ge 2(N_r + t_r) + 1 > N_r + t_r$, the forced
intervals $[N_r - 1, N_r + t_r]$ are pairwise disjoint. At each stage
$r$, $G_{N_r - 1} \le g_{\max} N_r$ while
$L_0 t_r \ge (g_{\max} + \varepsilon) N_r + L_0 r$, so
$L_0 t_r - G_{N_r - 1} \ge \varepsilon N_r + L_0 r \to +\infty$, and
clause (a1) gives $x(c) \notin \mathbb{Q}$ for every
$c \in \mathcal{F}_\varepsilon$.

Because $N_{s+1} + t_{s+1} + 1 > 2(N_s + t_s + 1)$ and
$t_s + 2 \le N_s + t_s + 1$, the cumulative number of fixed bits prior
to stage $r$ obeys
$\sum_{s < r}(t_s + 2) \le 2(N_{r-1} + t_{r-1} + 1) = \frac{2}{r+1} N_r = o(N_r)$.
For $N \in (N_r - 1, N_{r+1} - 1]$, the fraction of free bits among the
first $N$ positions decreases across $[N_r - 1, N_r + t_r + 1]$ and
increases across $(N_r + t_r + 1, N_{r+1} - 1]$, so its asymptotic
minimum occurs at $N = N_r + t_r + 1$, where

$$
\frac{N_r - o(N_r)}{N_r + \beta N_r + o(N_r)} \longrightarrow \frac{1}{1 + \beta} = \frac{L_0}{L_0 + g_{\max} + \varepsilon}.
$$

Since each free bit gives two choices,
$\liminf_{N \to \infty} \frac{1}{N}\log_2 \#\{\text{length-}N\text{ prefixes of }\mathcal{F}_\varepsilon\} \ge \frac{L_0}{L_0 + g_{\max} + \varepsilon}$,
approaching $0.96566...$ (`L1206` $B_0$), $0.97066...$ (`L1206` $B_1$),
$0.94639...$ (`L9960`), and $0.88330...$ (`L9400`).

## 3. Proof of clause (b): generalized Theorem DR-0

Suppose $\{B_0, B_1\}$ is prefix-free and $c \in \{0, 1\}^{\mathbb{N}}$
satisfies hypotheses (1) and (2). Discarding a finite prefix shifts
$G_{j_i}$ by a constant (absorbed into $B$), so assume for contradiction
that an integer $x_0 \in \mathbb{Z}$ follows $c$ from index $0$, with
integer states $x_m \in \mathbb{Z}$ ($m \ge 0$).

**Growth envelope.** Put $\gamma = \max(|x^*_0|, |x^*_1|)$,
$g_{\min} = \min(g(0), g(1)) > 0$, and
$c_0 = \gamma (2^{g_{\min}} + 1)/(2^{g_{\min}} - 1) \ge \gamma$. For
every $m \ge 0$, $x_{m+1} - x^*_{a_m} = 2^{g(a_m)}(x_m - x^*_{a_m})$
and $(2^{g(a_m)} + 1)/(2^{g(a_m)} - 1) \le (2^{g_{\min}} + 1)/(2^{g_{\min}} - 1)$
imply

$$
|x_{m+1}| + c_0 \le 2^{g(a_m)}(|x_m| + \gamma) + \gamma + c_0 \le 2^{g(a_m)} |x_m| + c_0(2^{g(a_m)} - 1) + c_0 = 2^{g(a_m)}(|x_m| + c_0).
$$

By induction, $|x_j| + c_0 \le (|x_0| + c_0) 2^{G_j}$ for all $j \ge 0$.

**Double-run congruences.** Fix stretch $i$ starting at $j = j_i$ with
run lengths $k = k_i \ge 1$ and $k' = k'_i \ge 0$.

- After $B_0^{k+1}$,
  $D_0 x_{j+k+1} + C_0 = (3^{O_0}/2^{L_0})^{k+1}(D_0 x_j + C_0)$. Since
  both sides are integers and $\gcd(2, 3) = 1$,
  $2^{L_0(k+1)} \mid (D_0 x_j + C_0)$. Put
  $M_i = (D_0 x_j + C_0) / 2^{L_0(k+1)} \in \mathbb{Z}$. Using
  $|D_0 x_j + C_0| = D_0 |x_j - x^*_0| \le D_0(|x_j| + c_0)$ and
  hypothesis (1) ($G_j \le L_0 k + B$),

$$
|M_i| \le \frac{D_0(|x_0| + c_0) 2^{L_0 k + B}}{2^{L_0(k + 1)}} = \frac{D_0(|x_0| + c_0) 2^B}{2^{L_0}} = K_0,
$$

  an absolute bound independent of $i$.

- At $x_{j+k+1} = (3^{O_0(k+1)} M_i - C_0)/D_0$, executing $B_1^{k'+1}$
  forces $2^{L_1(k'+1)} \mid (D_1 x_{j+k+1} + C_1)$. Multiplying by the
  odd integer $D_0$ yields

$$
2^{L_1(k'+1)} \mid \bigl(D_1 \cdot 3^{O_0(k+1)} M_i - K_\Delta\bigr), \qquad K_\Delta = D_1 C_0 - D_0 C_1 \ne 0.
$$

- Hypothesis (2) with $r = 1$ gives $k'_i \to +\infty$ as $i \to \infty$
  (since $O_0 \max k_{i+s} \ge 1 \implies \log_2 \ge 0$). Pick $i_0$ so
  that $L_1(k'_i + 1) \ge v_* + 3$ for all $i \ge i_0$. Because $D_1$
  and $3^{O_0(k_i + 1)}$ are odd, $M_i = 0$ is impossible (it would
  force $2^{v_* + 3} \mid K_\Delta$); moreover $v_2(M_i) = v_*$, and
  dividing by $2^{v_*}$ yields

$$
D_1 \cdot 3^{O_0(k_i + 1)} (M_i / 2^{v_*}) \equiv K_\Delta / 2^{v_*} \pmod{2^{L_1(k'_i + 1) - v_*}}. \tag{3.1}
$$

**Pigeonhole and contradiction.** Put $r = 2 \lfloor K_0 \rfloor + 1$
(an upper bound on the number of nonzero integers $M$ with
$|M| \le K_0$). For every $i \ge i_0$, among the $r + 1$ stretches
$i, i + 1, \dots, i + r$, pigeonhole yields $u < v$ in
$\{i, \dots, i + r\}$ with $M_u = M_v$.

- *Case 1 ($k_u = k_v$):* Then
  $D_0 x_{j_u} + C_0 = 2^{L_0(k_u + 1)} M_u = D_0 x_{j_v} + C_0$, so
  $x_{j_u} = x_{j_v}$ with $j_u < j_v$. By determinism of $T$, with bit
  start positions $S(j_u) < S(j_v)$, the binary parity word
  $w = B_{a_0} B_{a_1} \cdots$ is eventually periodic of binary period
  $P = S(j_v) - S(j_u) \ge 1$ past $N_1 = S(j_u)$. Since
  $k'_s \to +\infty$, choose $s$ so that the $B_1^{k'_s + 1}$ run
  starts at bit position $T_s \ge N_1$ with
  $L_1(k'_s + 1) \ge P + L_1$. The $P$-periodic tail
  $w_{\mathrm{tail}}[t] = w[T_s + t]$ agrees with $B_1^\infty$ on
  $0 \le t < P + L_1$. For every $t \ge 0$, letting
  $t_0 = t \bmod P \in \{0, \dots, P - 1\}$ gives
  $w_{\mathrm{tail}}[t + L_1] = w_{\mathrm{tail}}[t_0 + L_1] = w_{\mathrm{tail}}[t_0] = w_{\mathrm{tail}}[t]$,
  so $w_{\mathrm{tail}} = B_1^\infty$. Then the $B_0$ block starting at
  $t = L_1(k'_s + 1)$ is a prefix of $B_1^\infty$, contradicting that
  $\{B_0, B_1\}$ is prefix-free.
- *Case 2 ($k_u \ne k_v$):* Dividing the two congruences (3.1) for $u$
  and $v$ by the odd integer $D_1 (M_u / 2^{v_*})$ yields
  $3^{O_0(k_v - k_u)} \equiv 1 \pmod{2^E}$, where
  $E = L_1 \min(k'_u + 1, k'_v + 1) - v_* \ge 3$. By lifting the
  exponent ($\mathrm{ord}_{2^E}(3) = 2^{E - 2}$ for every $E \ge 3$,
  proved by induction from $3^2 = 1 + 8$ via
  $(1 + 2^t u)^2 = 1 + 2^{t+1} u(1 + 2^{t-1} u)$ with $u$ odd),
  $2^{E - 2} \mid O_0(k_v - k_u)$. Hence

$$
E - 2 \le \log_2\bigl(O_0 |k_v - k_u|\bigr) \le \log_2\!\left(O_0 \max_{0 \le s \le r} k_{i+s}\right),
$$

  which gives
  $L_1 \min_{0 \le s \le r} k'_{i+s} - \log_2(O_0 \max_{0 \le s \le r} k_{i+s}) \le v_* + 2 - L_1$
  for all $i \ge i_0$, contradicting hypothesis (2). $\blacksquare$
